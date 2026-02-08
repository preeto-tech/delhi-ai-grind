"""Simple web interface for manim-generator."""

import os
import subprocess
import threading
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify, send_from_directory

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

# Store generation status
generation_status = {
    "running": False,
    "output": "",
    "error": None,
    "output_dir": None
}


@app.route('/')
def index():
    """Main page with form."""
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate():
    """Handle video generation request."""
    global generation_status
    
    if generation_status["running"]:
        return jsonify({"error": "Generation already in progress"}), 400
    
    data = request.json
    video_data = data.get('video_data', '').strip()
    manim_model = data.get('manim_model', 'gemini/gemini-2.5-flash')
    review_model = data.get('review_model', 'gemini/gemini-2.5-flash')
    review_cycles = int(data.get('review_cycles', 4))
    
    if not video_data:
        return jsonify({"error": "Video description is required"}), 400
    
    # Reset status
    generation_status = {
        "running": True,
        "output": "",
        "error": None,
        "output_dir": None
    }
    
    # Run generation in background thread
    thread = threading.Thread(
        target=run_generation,
        args=(video_data, manim_model, review_model, review_cycles)
    )
    thread.daemon = True
    thread.start()
    
    return jsonify({"status": "started", "message": "Generation started"})


def run_generation(video_data, manim_model, review_model, review_cycles):
    """Run the generation process."""
    global generation_status
    
    try:
        # Set up environment
        env = os.environ.copy()
        env['PATH'] = f"{os.path.expanduser('~/.local/bin')}:{env.get('PATH', '')}"
        if os.name == 'posix' and 'darwin' in os.uname().sysname.lower():
            env['PKG_CONFIG_PATH'] = "/opt/homebrew/lib/pkgconfig:/usr/local/lib/pkgconfig"
        
        # Build command
        cmd = [
            "uv", "run", "manim-generate",
            "--video-data", video_data,
            "--manim-model", manim_model,
            "--review-model", review_model,
            "--review-cycles", str(review_cycles),
            "--headless"
        ]
        
        # Run process
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            env=env,
            cwd=os.getcwd()
        )
        
        # Capture output
        output_lines = []
        for line in process.stdout:
            output_lines.append(line)
            generation_status["output"] = "".join(output_lines[-100:])  # Keep last 100 lines
        
        process.wait()
        
        if process.returncode == 0:
            # Find output directory
            output_dir = find_latest_output_dir()
            generation_status["output_dir"] = output_dir
            generation_status["running"] = False
        else:
            generation_status["error"] = "Generation failed"
            generation_status["running"] = False
            
    except Exception as e:
        generation_status["error"] = str(e)
        generation_status["running"] = False


def find_latest_output_dir():
    """Find the most recent output directory."""
    output_base = Path("output")
    if not output_base.exists():
        return None
    
    dirs = [d for d in output_base.iterdir() if d.is_dir()]
    if not dirs:
        return None
    
    return str(max(dirs, key=lambda p: p.stat().st_mtime))


@app.route('/status')
def status():
    """Get generation status."""
    return jsonify(generation_status)


@app.route('/output/<path:filename>')
def output_file(filename):
    """Serve output files."""
    output_dir = generation_status.get("output_dir")
    if not output_dir or not os.path.exists(output_dir):
        return "Output not found", 404
    
    return send_from_directory(output_dir, filename)


if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    templates_dir = Path("templates")
    templates_dir.mkdir(exist_ok=True)
    
    print("🌐 Starting Manim Generator Web Interface...")
    print("📝 Open http://localhost:5000 in your browser")
    print("Press Ctrl+C to stop")
    print()
    
    app.run(debug=True, host='0.0.0.0', port=5001)

