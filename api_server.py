"""
Production Flask API for Manim Video Generation with Redis Job Queue.

Features:
- Async job processing with Redis Queue (RQ)
- Job status tracking
- Video file serving
- Enhanced prompt engineering for text layout issues
- Audio generation support
"""

import os
import uuid
import logging
from datetime import datetime, timedelta
from pathlib import Path

from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from redis import Redis
from rq import Queue
from rq.job import Job

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
CORS(app)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

# Redis configuration
REDIS_HOST = os.getenv('REDIS_HOST', 'localhost')
REDIS_PORT = int(os.getenv('REDIS_PORT', 6379))
REDIS_DB = int(os.getenv('REDIS_DB', 0))

# Initialize Redis connection
redis_conn = Redis(host=REDIS_HOST, port=REDIS_PORT, db=REDIS_DB)
job_queue = Queue('manim_videos', connection=redis_conn)

# Storage configuration
VIDEOS_DIR = Path("generated_videos")
VIDEOS_DIR.mkdir(exist_ok=True)

# Video retention period (cleanup old videos)
VIDEO_RETENTION_HOURS = int(os.getenv('VIDEO_RETENTION_HOURS', 24))


def cleanup_old_videos():
    """Remove videos older than retention period."""
    try:
        cutoff_time = datetime.now() - timedelta(hours=VIDEO_RETENTION_HOURS)
        for video_dir in VIDEOS_DIR.iterdir():
            if video_dir.is_dir():
                if datetime.fromtimestamp(video_dir.stat().st_mtime) < cutoff_time:
                    import shutil
                    shutil.rmtree(video_dir, ignore_errors=True)
                    logger.info(f"Cleaned up old video directory: {video_dir}")
    except Exception as e:
        logger.error(f"Error during cleanup: {e}")


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    try:
        redis_conn.ping()
        return jsonify({
            "status": "healthy",
            "redis": "connected",
            "queue_size": len(job_queue)
        }), 200
    except Exception as e:
        return jsonify({
            "status": "unhealthy",
            "error": str(e)
        }), 503


@app.route('/api/v1/generate', methods=['POST'])
def generate_video():
    """
    Generate video from prompt.
    
    Request Body:
    {
        "prompt": "Your video description",
        "enable_audio": true,  // optional, default: true
        "manim_model": "gemini/gemini-2.5-flash",  // optional
        "review_model": "gemini/gemini-2.5-flash",  // optional
        "review_cycles": 5,  // optional, default: 5
        "tts_provider": "openai",  // optional
        "tts_voice": "alloy"  // optional
    }
    
    Response:
    {
        "job_id": "uuid",
        "status": "queued",
        "message": "Video generation started"
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'prompt' not in data:
            return jsonify({
                "error": "Missing 'prompt' in request body"
            }), 400
        
        prompt = data['prompt'].strip()
        if not prompt:
            return jsonify({
                "error": "Prompt cannot be empty"
            }), 400
        
        # Generate unique job ID
        job_id = str(uuid.uuid4())
        
        # Extract configuration
        config = {
            'job_id': job_id,
            'prompt': prompt,
            'enable_audio': data.get('enable_audio', False),  # Disable audio by default
            'manim_model': data.get('manim_model', 'gemini/gemini-2.0-flash-exp'),
            'review_model': data.get('review_model', 'gemini/gemini-2.0-flash-exp'),
            'review_cycles': data.get('review_cycles', 3),  # Reduce to 3 for faster testing
            'tts_provider': data.get('tts_provider', 'openai'),
            'tts_voice': data.get('tts_voice', 'alloy'),
            'tts_model': data.get('tts_model', 'tts-1'),
            'audio_speed': data.get('audio_speed', 1.0),
        }
        
        # Enqueue job
        job = job_queue.enqueue(
            'worker.generate_video_task',
            config,
            job_id=job_id,
            job_timeout='30m',  # 30 minute timeout
            result_ttl=VIDEO_RETENTION_HOURS * 3600,  # Keep result for retention period
            failure_ttl=3600  # Keep failed jobs for 1 hour
        )
        
        logger.info(f"Enqueued video generation job: {job_id}")
        
        return jsonify({
            "job_id": job_id,
            "status": "queued",
            "message": "Video generation started",
            "status_url": f"/api/v1/status/{job_id}",
            "video_url": f"/api/v1/video/{job_id}"
        }), 202
        
    except Exception as e:
        logger.error(f"Error in generate_video: {e}", exc_info=True)
        return jsonify({
            "error": "Internal server error",
            "details": str(e)
        }), 500


@app.route('/api/v1/status/<job_id>', methods=['GET'])
def get_job_status(job_id):
    """
    Get job status.
    
    Response:
    {
        "job_id": "uuid",
        "status": "queued|started|finished|failed",
        "progress": "Current step description",
        "result": {...},  // Only if finished
        "error": "...",  // Only if failed
        "created_at": "timestamp",
        "started_at": "timestamp",
        "ended_at": "timestamp"
    }
    """
    try:
        job = Job.fetch(job_id, connection=redis_conn)
        
        response = {
            "job_id": job_id,
            "status": job.get_status(),
            "created_at": job.created_at.isoformat() if job.created_at else None,
            "started_at": job.started_at.isoformat() if job.started_at else None,
            "ended_at": job.ended_at.isoformat() if job.ended_at else None,
        }
        
        # Add progress information if available
        if hasattr(job, 'meta') and job.meta:
            response['progress'] = job.meta.get('progress', '')
            response['current_step'] = job.meta.get('current_step', '')
        
        # Add result if finished
        if job.is_finished:
            response['result'] = job.result
            response['video_url'] = f"/api/v1/video/{job_id}"
        
        # Add error if failed
        if job.is_failed:
            response['error'] = str(job.exc_info) if job.exc_info else "Unknown error"
        
        return jsonify(response), 200
        
    except Exception as e:
        logger.error(f"Error fetching job status: {e}")
        return jsonify({
            "error": "Job not found",
            "job_id": job_id
        }), 404


@app.route('/api/v1/video/<job_id>', methods=['GET'])
def get_video(job_id):
    """
    Download generated video.
    
    Returns video file if generation is complete.
    """
    try:
        job = Job.fetch(job_id, connection=redis_conn)
        
        if not job.is_finished:
            return jsonify({
                "error": "Video not ready yet",
                "status": job.get_status(),
                "status_url": f"/api/v1/status/{job_id}"
            }), 202
        
        result = job.result
        if not result or 'video_path' not in result:
            return jsonify({
                "error": "Video generation failed or video not found"
            }), 404
        
        video_path = Path(result['video_path'])
        if not video_path.exists():
            return jsonify({
                "error": "Video file not found on disk"
            }), 404
        
        # Send video file
        return send_file(
            video_path,
            mimetype='video/mp4',
            as_attachment=True,
            download_name=f"manim_video_{job_id}.mp4"
        )
        
    except Exception as e:
        logger.error(f"Error serving video: {e}")
        return jsonify({
            "error": "Failed to retrieve video",
            "details": str(e)
        }), 500


@app.route('/api/v1/jobs', methods=['GET'])
def list_jobs():
    """
    List all jobs with optional status filter.
    
    Query params:
    - status: queued|started|finished|failed
    - limit: number of jobs to return (default: 50)
    """
    try:
        status_filter = request.args.get('status')
        limit = int(request.args.get('limit', 50))
        
        # Get jobs from queue
        jobs_data = []
        
        if status_filter == 'queued' or not status_filter:
            queued_jobs = job_queue.jobs[:limit]
            for job in queued_jobs:
                jobs_data.append({
                    "job_id": job.id,
                    "status": "queued",
                    "created_at": job.created_at.isoformat() if job.created_at else None
                })
        
        if status_filter in ['started', 'finished', 'failed'] or not status_filter:
            # Get registry jobs
            from rq.registry import StartedJobRegistry, FinishedJobRegistry, FailedJobRegistry
            
            registries = []
            if status_filter == 'started' or not status_filter:
                registries.append(('started', StartedJobRegistry(queue=job_queue)))
            if status_filter == 'finished' or not status_filter:
                registries.append(('finished', FinishedJobRegistry(queue=job_queue)))
            if status_filter == 'failed' or not status_filter:
                registries.append(('failed', FailedJobRegistry(queue=job_queue)))
            
            for status, registry in registries:
                for job_id in list(registry.get_job_ids())[:limit]:
                    try:
                        job = Job.fetch(job_id, connection=redis_conn)
                        jobs_data.append({
                            "job_id": job_id,
                            "status": status,
                            "created_at": job.created_at.isoformat() if job.created_at else None,
                            "started_at": job.started_at.isoformat() if job.started_at else None,
                            "ended_at": job.ended_at.isoformat() if job.ended_at else None
                        })
                    except:
                        continue
        
        return jsonify({
            "jobs": jobs_data[:limit],
            "count": len(jobs_data[:limit])
        }), 200
        
    except Exception as e:
        logger.error(f"Error listing jobs: {e}")
        return jsonify({
            "error": "Failed to list jobs",
            "details": str(e)
        }), 500


@app.route('/api/v1/cleanup', methods=['POST'])
def trigger_cleanup():
    """Manually trigger cleanup of old videos."""
    try:
        cleanup_old_videos()
        return jsonify({
            "message": "Cleanup completed successfully"
        }), 200
    except Exception as e:
        logger.error(f"Cleanup error: {e}")
        return jsonify({
            "error": "Cleanup failed",
            "details": str(e)
        }), 500


if __name__ == '__main__':
    # Run cleanup on startup
    cleanup_old_videos()
    
    # Start Flask app
    port = int(os.getenv('API_PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    
    logger.info(f"Starting Manim Video Generation API on port {port}")
    logger.info(f"Redis: {REDIS_HOST}:{REDIS_PORT}")
    logger.info(f"Video retention: {VIDEO_RETENTION_HOURS} hours")
    
    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug,
        threaded=True
    )
