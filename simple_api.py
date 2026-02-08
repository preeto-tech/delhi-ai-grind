"""
Simple Flask API that works without worker subprocess issues.
Executes video generation directly in the API process.
"""

import os
import uuid
import time
import threading
from pathlib import Path
from datetime import datetime

from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure environment
# GOOGLE_API_KEY should be set in .env file
# LiteLLM will automatically use GOOGLE_API_KEY from environment

app = Flask(__name__)
CORS(app)

# Storage
VIDEOS_DIR = Path("generated_videos")
VIDEOS_DIR.mkdir(exist_ok=True)

# Job storage (in-memory for simplicity)
jobs = {}

def generate_video_via_command(job_id, video_data, model=None, review_cycles=4, enable_audio=False, tts_provider="system", tts_voice="Samantha", tts_model="tts-1", audio_model=None, audio_temperature=0.7, audio_speed=1.0, max_retries=0, retry_backoff=1.5):
    """Generate video by running the manim-generate command (like interactive mode)."""
    import subprocess
    
    try:
        jobs[job_id]['status'] = 'started'
        jobs[job_id]['progress'] = 'Initializing'
        
        output_dir = VIDEOS_DIR / job_id
        output_dir.mkdir(exist_ok=True)
        
        # Set defaults
        if not model:
            model = "gemini/gemini-2.5-flash"
        if not audio_model:
            audio_model = model
        
        # Build command similar to interactive mode
        env = os.environ.copy()
        env['PATH'] = f"{os.path.expanduser('~/.local/bin')}:{env.get('PATH', '')}"
        if os.name == 'posix' and 'darwin' in os.uname().sysname.lower():
            env['PKG_CONFIG_PATH'] = "/opt/homebrew/lib/pkgconfig:/usr/local/lib/pkgconfig"
        
        # Try to use uv first
        cmd = [
            "uv", "run", "manim-generate",
            "--video-data", video_data,
            "--manim-model", model,
            "--review-model", model,
            "--review-cycles", str(review_cycles),
            "--output-dir", str(output_dir),
            "--max-retries", str(max_retries),
            "--retry-backoff", str(retry_backoff),
            "--headless",  # Run in headless mode for API
        ]
        
        # Add audio flags if enabled
        if enable_audio:
            cmd.extend([
                "--enable-audio",
                "--tts-provider", tts_provider,
                "--tts-voice", tts_voice,
                "--tts-model", tts_model,
                "--audio-model", audio_model,
                "--audio-temperature", str(audio_temperature),
                "--audio-speed", str(audio_speed),
            ])
        
        # Check if uv is available, otherwise use python
        uv_path = os.path.expanduser("~/.local/bin/uv")
        if not os.path.exists(uv_path):
            # Try to find uv in PATH
            import shutil
            uv_cmd = shutil.which("uv")
            if uv_cmd:
                cmd[0] = uv_cmd
            elif os.path.exists(".venv/bin/python"):
                # Use venv python
                cmd = [
                    ".venv/bin/python", "-m", "manim_generator.main",
                    "--video-data", video_data,
                    "--manim-model", model,
                    "--review-model", model,
                    "--review-cycles", str(review_cycles),
                    "--output-dir", str(output_dir),
                    "--max-retries", str(max_retries),
                    "--retry-backoff", str(retry_backoff),
                    "--headless",  # Run in headless mode for API
                ]
                if enable_audio:
                    cmd.extend([
                        "--enable-audio",
                        "--tts-provider", tts_provider,
                        "--tts-voice", tts_voice,
                        "--tts-model", tts_model,
                        "--audio-model", audio_model,
                        "--audio-temperature", str(audio_temperature),
                        "--audio-speed", str(audio_speed),
                    ])
            else:
                cmd = [
                    "python", "-m", "manim_generator.main",
                    "--video-data", video_data,
                    "--manim-model", model,
                    "--review-model", model,
                    "--review-cycles", str(review_cycles),
                    "--output-dir", str(output_dir),
                    "--max-retries", str(max_retries),
                    "--retry-backoff", str(retry_backoff),
                    "--headless",  # Run in headless mode for API
                ]
                if enable_audio:
                    cmd.extend([
                        "--enable-audio",
                        "--tts-provider", tts_provider,
                        "--tts-voice", tts_voice,
                        "--tts-model", tts_model,
                        "--audio-model", audio_model,
                        "--audio-temperature", str(audio_temperature),
                        "--audio-speed", str(audio_speed),
                    ])
        
        jobs[job_id]['progress'] = 'Running generation command'
        
        # Run the command
        result = subprocess.run(
            cmd,
            env=env,
            cwd=os.getcwd(),
            capture_output=True,
            text=True
        )
        
        # Check for output video (could be in output_dir or a subdirectory)
        video_path = output_dir / "final_video.mp4"
        
        # Also check subdirectories (workflow might create timestamped folders)
        if not video_path.exists():
            # Look for final_video.mp4 in any subdirectory
            for subdir in output_dir.iterdir():
                if subdir.is_dir():
                    potential_video = subdir / "final_video.mp4"
                    if potential_video.exists():
                        video_path = potential_video
                        break
        
        if video_path.exists():
            jobs[job_id]['status'] = 'finished'
            jobs[job_id]['video_path'] = str(video_path)
            jobs[job_id]['progress'] = 'Complete'
        else:
            jobs[job_id]['status'] = 'failed'
            jobs[job_id]['error'] = f"Video generation failed. Exit code: {result.returncode}"
            if result.stdout:
                jobs[job_id]['error'] += f"\nOutput: {result.stdout[-1000:]}"  # Last 1000 chars
            if result.stderr:
                jobs[job_id]['error'] += f"\nError: {result.stderr[-1000:]}"
                
    except Exception as e:
        jobs[job_id]['status'] = 'failed'
        jobs[job_id]['error'] = str(e)
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()


def generate_video_sync(job_id, prompt, enable_audio=False, review_cycles=3):
    """Generate video synchronously (legacy method - kept for backward compatibility)."""
    import sys
    sys.path.insert(0, 'src')
    
    # Add Python bin to PATH so manim command is found
    python_bin = os.path.expanduser('~/Library/Python/3.11/bin')
    if python_bin not in os.environ['PATH']:
        os.environ['PATH'] = f"{python_bin}:{os.environ['PATH']}"
    
    from rich.console import Console
    from manim_generator.workflow import ManimWorkflow
    
    try:
        jobs[job_id]['status'] = 'started'
        jobs[job_id]['progress'] = 'Initializing'
        
        output_dir = VIDEOS_DIR / job_id
        output_dir.mkdir(exist_ok=True)
        
        # Enhanced prompt with layout rules
        enhanced_prompt = prompt + """

CRITICAL LAYOUT RULES:
- Screen: 1920x1080, Safe zone: x: -6 to +6, y: -3.5 to +3.5
- Title: Use .to_edge(UP, buff=0.5), scale=0.8-1.0
- Content: Position between y=-3.0 and y=2.5, scale=0.5-0.7
- Spacing: Minimum 0.4 units between elements
- Use VGroup with .arrange(DOWN, buff=0.5) for stacking
- Never use scale > 1.0 for text
"""
        
        # Use direct Gemini API (requires GOOGLE_API_KEY in environment)
        config = {
            'manim_model': 'gemini/gemini-2.0-flash-exp',
            'review_model': 'gemini/gemini-2.0-flash-exp',
            'review_cycles': review_cycles,
            'output_dir': str(output_dir),
            'manim_logs': False,
            'streaming': False,
            'temperature': 0.4,
            'vision_enabled': True,
            'reasoning': None,
            'provider': None,
            'success_threshold': 100,
            'frame_extraction_mode': 'highest_density',
            'frame_count': 1,
            'headless': False,
            'scene_timeout': 120,
            'enable_audio': enable_audio,
            'tts_provider': 'system',  # Use system TTS (macOS 'say' command)
            'tts_voice': 'Samantha',  # macOS voice
            'tts_model': 'tts-1',
            'audio_model': 'gemini/gemini-2.0-flash-exp',
            'audio_temperature': 0.7,
            'audio_speed': 1.0,
            'max_retries': 0,  # 0 = unlimited retries (keep waiting)
            'retry_backoff': 1.5,  # Exponential backoff multiplier
        }
        
        console = Console()
        
        # Auto-skip model cost prompts by providing empty input
        import sys
        from io import StringIO
        old_stdin = sys.stdin
        sys.stdin = StringIO('\n\n\n')
        
        workflow = ManimWorkflow(config, console, enhanced_prompt)
        
        sys.stdin = old_stdin
        
        # Generate (with delay to avoid rate limits)
        jobs[job_id]['progress'] = 'Generating code'
        import time
        time.sleep(2)  # Small delay before first API call
        current_code, _ = workflow.generate_initial_code(enhanced_prompt)
        
        # Execute
        jobs[job_id]['progress'] = 'Executing code'
        success, frames, logs, successful_scenes = workflow.execute_code(current_code, "Initial")
        workflow.initial_success = success
        working_code = current_code if success else None
        
        # Review cycles (with delays to avoid rate limits)
        jobs[job_id]['progress'] = f'Review cycles (0/{review_cycles})'
        for cycle in range(review_cycles):
            jobs[job_id]['progress'] = f'Review cycle {cycle+1}/{review_cycles}'
            time.sleep(3)  # Delay between review cycles to avoid rate limits
            current_code, new_working_code, logs = workflow.review_and_update_code(
                current_code, logs, frames, enhanced_prompt, successful_scenes
            )
            working_code = new_working_code if new_working_code else working_code
            
            if working_code:
                success, frames, logs, successful_scenes = workflow.execute_code(
                    current_code, f"Revision {cycle+1}"
                )
        
        # Finalize - save code and render video automatically
        jobs[job_id]['progress'] = 'Finalizing'
        
        if working_code:
            from manim_generator.utils.file import save_code_to_file
            from manim_generator.utils.video import render_and_concat
            
            saved_file = save_code_to_file(working_code, filename=f"{output_dir}/video.py")
            video_path = render_and_concat(saved_file, str(output_dir), "final_video.mp4")
            
            # Add audio if enabled
            if enable_audio and video_path:
                jobs[job_id]['progress'] = 'Adding audio'
                try:
                    from manim_generator.utils.audio import AudioGenerator
                    
                    audio_gen = AudioGenerator(config, console, str(output_dir), enhanced_prompt)
                    
                    # Extract scene durations
                    try:
                        scene_durations = audio_gen.extract_video_durations(saved_file)
                    except Exception as e:
                        print(f"Failed to extract durations: {e}")
                        scene_durations = {}
                    
                    if scene_durations:
                        # Generate narration script
                        script_data = audio_gen.generate_narration_script(
                            working_code, scene_durations, frames
                        )
                        
                        if script_data and script_data.get('scenes'):
                            # Generate audio files
                            scene_audio_files = audio_gen.generate_audio_from_script(script_data)
                            
                            if scene_audio_files:
                                # Mix audio with video
                                video_with_audio = audio_gen.synchronize_and_mix_audio(
                                    video_path, scene_audio_files, scene_durations, script_data
                                )
                                
                                if video_with_audio:
                                    video_path = video_with_audio
                except Exception as e:
                    print(f"Audio generation failed: {e}")
                    # Continue without audio
        else:
            video_path = None
        
        if video_path and Path(video_path).exists():
            jobs[job_id]['status'] = 'finished'
            jobs[job_id]['video_path'] = str(video_path)
            jobs[job_id]['progress'] = 'Complete'
        else:
            jobs[job_id]['status'] = 'failed'
            jobs[job_id]['error'] = 'Video generation failed'
            
    except Exception as e:
        jobs[job_id]['status'] = 'failed'
        jobs[job_id]['error'] = str(e)
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()


@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy"}), 200


@app.route('/api/v1/generate', methods=['POST'])
def generate():
    """Generate video using command-line approach (like interactive mode).
    
    Request body parameters:
    - prompt (required): Video description text
    - model (optional): LLM model to use (default: "gemini/gemini-2.5-flash")
    - review_cycles (optional): Number of review cycles (default: 4)
    - enable_audio (optional): Enable audio narration (default: false)
    - tts_provider (optional): TTS provider - system/openai/google/azure/elevenlabs (default: "system")
    - tts_voice (optional): TTS voice name (default: "Samantha" for system)
    - tts_model (optional): TTS model (default: "tts-1")
    - audio_model (optional): Model for narration script generation (defaults to model)
    - audio_temperature (optional): Temperature for script generation (default: 0.7)
    - audio_speed (optional): Audio speed multiplier (default: 1.0)
    - max_retries (optional): Max retries for API calls, 0 = unlimited (default: 0)
    - retry_backoff (optional): Exponential backoff multiplier (default: 1.5)
    """
    data = request.get_json()
    
    if not data or 'prompt' not in data:
        return jsonify({"error": "Missing 'prompt' in request body"}), 400
    
    job_id = str(uuid.uuid4())
    
    # Extract all parameters from request body
    video_data = data['prompt']
    model = data.get('model', 'gemini/gemini-2.5-flash')
    review_cycles = data.get('review_cycles', 4)
    enable_audio = data.get('enable_audio', False)
    tts_provider = data.get('tts_provider', 'system')
    tts_voice = data.get('tts_voice', 'Samantha')
    tts_model = data.get('tts_model', 'tts-1')
    audio_model = data.get('audio_model', model)  # Defaults to model if not specified
    audio_temperature = data.get('audio_temperature', 0.7)
    audio_speed = data.get('audio_speed', 1.0)
    max_retries = data.get('max_retries', 0)
    retry_backoff = data.get('retry_backoff', 1.5)
    
    jobs[job_id] = {
        'job_id': job_id,
        'status': 'queued',
        'progress': 'Queued',
        'created_at': datetime.now().isoformat(),
        'prompt': video_data,
        'model': model,
        'review_cycles': review_cycles,
        'enable_audio': enable_audio,
        'tts_provider': tts_provider,
    }
    
    # Start generation in background thread using command approach
    thread = threading.Thread(
        target=generate_video_via_command,
        args=(
            job_id,
            video_data,
            model,
            review_cycles,
            enable_audio,
            tts_provider,
            tts_voice,
            tts_model,
            audio_model,
            audio_temperature,
            audio_speed,
            max_retries,
            retry_backoff,
        )
    )
    thread.daemon = True
    thread.start()
    
    return jsonify({
        "job_id": job_id,
        "status": "queued",
        "message": "Video generation started",
        "status_url": f"/api/v1/status/{job_id}",
        "video_url": f"/api/v1/video/{job_id}",
        "config": {
            "model": model,
            "review_cycles": review_cycles,
            "enable_audio": enable_audio,
            "tts_provider": tts_provider,
        }
    }), 202


@app.route('/api/v1/status/<job_id>', methods=['GET'])
def status(job_id):
    if job_id not in jobs:
        return jsonify({"error": "Job not found"}), 404
    
    return jsonify(jobs[job_id]), 200


@app.route('/api/v1/video/<job_id>', methods=['GET'])
def video(job_id):
    if job_id not in jobs:
        return jsonify({"error": "Job not found"}), 404
    
    job = jobs[job_id]
    
    if job['status'] != 'finished':
        return jsonify({
            "error": "Video not ready",
            "status": job['status'],
            "progress": job.get('progress', '')
        }), 202
    
    video_path = Path(job['video_path'])
    if not video_path.exists():
        return jsonify({"error": "Video file not found"}), 404
    
    return send_file(video_path, mimetype='video/mp4', as_attachment=True, download_name=f"video_{job_id}.mp4")


@app.route('/api/v1/jobs', methods=['GET'])
def list_jobs():
    return jsonify({
        "jobs": list(jobs.values()),
        "count": len(jobs)
    }), 200


@app.route('/api/v1/videos/with-audio', methods=['GET'])
def list_videos_with_audio():
    """List all completed videos that have audio."""
    videos = []
    
    for video_dir in VIDEOS_DIR.iterdir():
        if video_dir.is_dir():
            video_file = video_dir / "final_video.mp4"
            audio_dir = video_dir / "audio"
            
            if video_file.exists() and audio_dir.exists():
                # Check if audio files exist
                audio_files = list(audio_dir.glob("*.wav")) + list(audio_dir.glob("*.mp3"))
                if audio_files:
                    # Get video info
                    import subprocess
                    try:
                        result = subprocess.run(
                            ['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type', 
                             '-of', 'default=noprint_wrappers=1:nokey=1', str(video_file)],
                            capture_output=True, text=True
                        )
                        has_audio_stream = 'audio' in result.stdout
                    except:
                        has_audio_stream = False
                    
                    if has_audio_stream:
                        file_size = video_file.stat().st_size
                        created_time = video_file.stat().st_mtime
                        
                        videos.append({
                            "id": video_dir.name,
                            "filename": "final_video.mp4",
                            "size_bytes": file_size,
                            "size_mb": round(file_size / 1024 / 1024, 2),
                            "created_at": created_time,
                            "has_audio": True,
                            "video_url": f"/api/v1/stream/{video_dir.name}",
                            "download_url": f"/api/v1/video/{video_dir.name}"
                        })
    
    # Sort by creation time (newest first)
    videos.sort(key=lambda x: x['created_at'], reverse=True)
    
    return jsonify({
        "videos": videos,
        "count": len(videos)
    }), 200


@app.route('/api/v1/videos/without-audio', methods=['GET'])
def list_videos_without_audio():
    """List all completed videos that don't have audio."""
    videos = []
    
    for video_dir in VIDEOS_DIR.iterdir():
        if video_dir.is_dir():
            video_file = video_dir / "final_video.mp4"
            audio_dir = video_dir / "audio"
            
            if video_file.exists():
                # Check if no audio or no audio stream
                has_audio_files = audio_dir.exists() and (list(audio_dir.glob("*.wav")) + list(audio_dir.glob("*.mp3")))
                
                # Check audio stream
                import subprocess
                try:
                    result = subprocess.run(
                        ['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type', 
                         '-of', 'default=noprint_wrappers=1:nokey=1', str(video_file)],
                        capture_output=True, text=True
                    )
                    has_audio_stream = 'audio' in result.stdout
                except:
                    has_audio_stream = False
                
                if not has_audio_files or not has_audio_stream:
                    file_size = video_file.stat().st_size
                    created_time = video_file.stat().st_mtime
                    
                    videos.append({
                        "id": video_dir.name,
                        "filename": "final_video.mp4",
                        "size_bytes": file_size,
                        "size_mb": round(file_size / 1024 / 1024, 2),
                        "created_at": created_time,
                        "has_audio": False,
                        "video_url": f"/api/v1/stream/{video_dir.name}",
                        "download_url": f"/api/v1/video/{video_dir.name}"
                    })
    
    # Sort by creation time (newest first)
    videos.sort(key=lambda x: x['created_at'], reverse=True)
    
    return jsonify({
        "videos": videos,
        "count": len(videos)
    }), 200


@app.route('/api/v1/stream/<video_id>', methods=['GET'])
def stream_video(video_id):
    """Stream video directly for frontend playback (no download)."""
    video_path = VIDEOS_DIR / video_id / "final_video.mp4"
    
    if not video_path.exists():
        return jsonify({"error": "Video not found"}), 404
    
    return send_file(
        video_path,
        mimetype='video/mp4',
        as_attachment=False,  # Stream, don't download
        download_name=None
    )


@app.route('/api/v1/delete/<video_id>', methods=['DELETE'])
def delete_video(video_id):
    """Delete a video and all its associated files by ID."""
    import shutil
    
    video_dir = VIDEOS_DIR / video_id
    
    if not video_dir.exists():
        return jsonify({"error": "Video not found"}), 404
    
    try:
        # Remove the entire video directory
        shutil.rmtree(video_dir)
        
        # Also remove from jobs dict if it exists
        if video_id in jobs:
            del jobs[video_id]
        
        return jsonify({
            "message": "Video deleted successfully",
            "video_id": video_id
        }), 200
        
    except Exception as e:
        return jsonify({
            "error": "Failed to delete video",
            "details": str(e)
        }), 500


if __name__ == '__main__':
    port = int(os.getenv('API_PORT', 5002))
    print(f"🚀 Starting Simple Manim API on port {port}")
    print(f"📝 Test: curl http://localhost:{port}/health")
    app.run(host='0.0.0.0', port=port, debug=False, threaded=True)
