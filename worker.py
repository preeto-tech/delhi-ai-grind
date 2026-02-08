"""
Redis Queue Worker for Video Generation.

This worker processes video generation jobs asynchronously.
"""

import os
import sys
import time
import logging
import shutil
from pathlib import Path
from datetime import datetime

from rq import get_current_job

# Add project root and src to path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)
sys.path.insert(0, os.path.join(project_root, 'src'))

from rich.console import Console
from manim_generator.utils.config import Config
from manim_generator.utils.file import load_video_data
from manim_generator.workflow import ManimWorkflow
from manim_generator.utils.usage import format_duration, get_usage_totals

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def update_job_progress(message: str, step: str = ""):
    """Update job progress in Redis."""
    try:
        job = get_current_job()
        if job:
            job.meta['progress'] = message
            job.meta['current_step'] = step
            job.meta['updated_at'] = datetime.now().isoformat()
            job.save_meta()
            logger.info(f"Progress: {message}")
    except Exception as e:
        logger.warning(f"Failed to update job progress: {e}")


def enhance_prompt_for_layout(prompt: str) -> str:
    """
    Enhance the user prompt with specific instructions to prevent text overlap
    and out-of-screen issues.
    
    This is the key improvement to fix layout problems.
    """
    layout_instructions = """

CRITICAL LAYOUT REQUIREMENTS (MUST FOLLOW):
1. Screen dimensions: 1920x1080 (16:9 aspect ratio)
2. Safe zone: Keep all content within 1600x900 centered area
3. Title positioning: Always at y=3.0 to 3.2 (top of screen)
4. Content positioning: Between y=-3.0 and y=2.5
5. Text scaling: Use scale=0.6 to 0.8 for body text, scale=0.9 to 1.0 for titles
6. Spacing: Minimum 0.5 units between text elements
7. Alignment: Use .arrange(DOWN, buff=0.5) for vertical stacking
8. Margins: Leave 0.5 units margin from screen edges

LAYOUT BEST PRACTICES:
- Use VGroup to group related elements and position them together
- Always check text width with get_width() before positioning
- Use .move_to() with explicit coordinates instead of relative positioning
- For multiple text lines, use .arrange(DOWN, buff=0.4, aligned_edge=LEFT)
- Scale down text if it exceeds 12 units width
- Use .to_edge(UP, buff=0.5) for titles instead of manual positioning
- Test positioning: title at TOP, content in CENTER, never overlap

FORBIDDEN PRACTICES:
- Never use .next_to() without checking boundaries
- Never stack more than 5 text elements vertically without scaling
- Never use scale > 1.2 for text
- Never position text at y > 3.5 or y < -3.5
- Never create text longer than 80 characters without wrapping

"""
    
    return prompt + layout_instructions


def generate_video_task(config: dict) -> dict:
    """
    Main task function for video generation.
    
    Args:
        config: Configuration dictionary with job parameters
        
    Returns:
        dict: Result with video path and metadata
    """
    job_id = config['job_id']
    prompt = config['prompt']
    
    logger.info(f"Starting video generation for job {job_id}")
    update_job_progress("Initializing video generation", "init")
    
    start_time = time.time()
    
    # Create a dummy console that doesn't output anything to prevent Rich crashes in worker
    class DummyConsole:
        def print(self, *args, **kwargs):
            pass
        def rule(self, *args, **kwargs):
            pass
        def clear(self, *args, **kwargs):
            pass
        def log(self, *args, **kwargs):
            pass
    
    console = DummyConsole()
    
    # Set environment variables to prevent crashes
    os.environ['MANIM_DISABLE_CACHING'] = '1'
    os.environ['MPLBACKEND'] = 'Agg'  # Use non-interactive backend
    
    try:
        # Create output directory for this job
        output_base = Path("generated_videos") / job_id
        output_base.mkdir(parents=True, exist_ok=True)
        
        # Enhance prompt with layout instructions
        enhanced_prompt = enhance_prompt_for_layout(prompt)
        
        update_job_progress("Enhanced prompt with layout instructions", "prompt_enhancement")
        
        # Build configuration for workflow
        workflow_config = {
            'manim_model': config.get('manim_model', 'gemini/gemini-2.5-flash'),
            'review_model': config.get('review_model', 'gemini/gemini-2.5-flash'),
            'review_cycles': config.get('review_cycles', 5),
            'output_dir': str(output_base),
            'manim_logs': True,  # Enable logs for debugging
            'streaming': False,
            'temperature': 0.4,
            'vision_enabled': True,
            'reasoning': None,
            'provider': None,
            'success_threshold': 100,
            'frame_extraction_mode': 'highest_density',
            'frame_count': 1,  # Extract only 1 frame to speed up
            'headless': False,  # Must be False to prevent Rich console crashes
            'scene_timeout': 120,  # 2 minutes per scene
            'enable_audio': config.get('enable_audio', False),  # Disable audio by default
            'tts_provider': config.get('tts_provider', 'openai'),
            'tts_voice': config.get('tts_voice', 'alloy'),
            'tts_model': config.get('tts_model', 'tts-1'),
            'audio_model': config.get('manim_model', 'gemini/gemini-2.5-flash'),
            'audio_temperature': 0.7,
            'audio_speed': config.get('audio_speed', 1.0),
        }
        
        update_job_progress("Configuration prepared", "config")
        
        # Initialize workflow
        try:
            workflow = ManimWorkflow(workflow_config, console, enhanced_prompt)
        except Exception as e:
            logger.error(f"Failed to initialize workflow: {e}")
            raise Exception(f"Workflow initialization failed: {str(e)}")
        
        # Generate initial code
        update_job_progress("Generating initial Manim code", "initial_generation")
        try:
            current_code, main_messages = workflow.generate_initial_code(enhanced_prompt)
        except Exception as e:
            logger.error(f"Code generation failed: {e}")
            raise Exception(f"Code generation failed: {str(e)}")
        
        # Execute initial code
        update_job_progress("Executing initial code", "initial_execution")
        success, last_frames, combined_logs, successful_scenes = workflow.execute_code(
            current_code, "Initial"
        )
        workflow.initial_success = success
        working_code = current_code if success else None
        
        # Review and update cycles
        update_job_progress(f"Starting {workflow_config['review_cycles']} review cycles", "review_cycles")
        current_code, new_working_code, combined_logs = workflow.review_and_update_code(
            current_code, combined_logs, last_frames, enhanced_prompt, successful_scenes
        )
        working_code = new_working_code if new_working_code else working_code
        
        # Finalize output
        update_job_progress("Finalizing and rendering video", "finalization")
        video_path = workflow.finalize_output(working_code, current_code, combined_logs, last_frames)
        
        end_time = time.time()
        workflow_duration = end_time - start_time
        
        # Prepare result
        token_usage_tracking = workflow.usage_tracker.get_tracking_data()
        total_prompt_tokens, total_completion_tokens = get_usage_totals(token_usage_tracking)
        
        result = {
            'job_id': job_id,
            'status': 'completed',
            'video_path': str(video_path) if video_path else None,
            'success': working_code is not None,
            'duration_seconds': workflow_duration,
            'duration_human': format_duration(workflow_duration),
            'stats': {
                'review_cycles': workflow.cycles_completed,
                'total_executions': workflow.execution_count,
                'successful_executions': workflow.successful_executions,
                'initial_success': workflow.initial_success,
            },
            'usage': {
                'total_tokens': token_usage_tracking['total_tokens'],
                'prompt_tokens': total_prompt_tokens,
                'completion_tokens': total_completion_tokens,
                'total_cost_usd': token_usage_tracking['total_cost'],
                'llm_time_seconds': token_usage_tracking['total_llm_time'],
            },
            'output_dir': str(output_base),
            'completed_at': datetime.now().isoformat(),
        }
        
        update_job_progress("Video generation completed successfully", "completed")
        logger.info(f"Job {job_id} completed successfully in {format_duration(workflow_duration)}")
        
        return result
        
    except Exception as e:
        logger.error(f"Job {job_id} failed: {e}", exc_info=True)
        update_job_progress(f"Failed: {str(e)}", "failed")
        
        # Clean up output directory on failure
        try:
            output_base = Path("generated_videos") / job_id
            if output_base.exists():
                shutil.rmtree(output_base, ignore_errors=True)
        except:
            pass
        
        raise Exception(f"Video generation failed: {str(e)}")


if __name__ == '__main__':
    # This allows running the worker directly
    from rq import Worker, Queue
    from redis import Redis
    
    redis_host = os.getenv('REDIS_HOST', 'localhost')
    redis_port = int(os.getenv('REDIS_PORT', 6379))
    redis_db = int(os.getenv('REDIS_DB', 0))
    
    redis_conn = Redis(host=redis_host, port=redis_port, db=redis_db)
    
    queue = Queue('manim_videos', connection=redis_conn)
    worker = Worker([queue], connection=redis_conn)
    logger.info("Starting RQ worker for manim_videos queue")
    worker.work()
