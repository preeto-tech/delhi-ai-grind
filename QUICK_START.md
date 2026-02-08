# Quick Start Guide - Manim Video Generation API

## ⚠️ Important: Python Version

This project requires **Python 3.10 or higher** due to type hint syntax.

Your current Python version: **3.9.6** ❌

## 🔧 Solution: Install Python 3.11

### Option 1: Using Homebrew (Recommended)

```bash
# Install Python 3.11
brew install python@3.11

# Verify installation
python3.11 --version
# Should show: Python 3.11.x

# Install dependencies
python3.11 -m pip install flask flask-cors redis rq
python3.11 -m pip install rich manim litellm opencv-python python-dotenv
```

### Option 2: Automated Script

```bash
./install_python311.sh
```

## 🚀 Running the API (After Installing Python 3.11)

### Step 1: Start Redis

```bash
brew services start redis
redis-cli ping  # Should return PONG
```

### Step 2: Configure API Keys

Edit `.env` file:
```bash
OPENROUTER_API_KEY=your_key_here
OPENAI_API_KEY=your_key_here  # For TTS
```

### Step 3: Start API Server

```bash
# Terminal 1
export API_PORT=5001
python3.11 api_server.py
```

### Step 4: Start Worker

```bash
# Terminal 2
python3.11 worker.py
```

### Step 5: Test the API

```bash
# Terminal 3
python3.11 test_api_simple.py
```

## 🐳 Alternative: Use Docker (No Python Version Issues)

Docker handles all dependencies automatically:

```bash
# Make sure Docker is installed
docker --version

# Start everything
docker-compose up -d

# View logs
docker-compose logs -f

# Test
curl http://localhost:5000/health
```

## 📡 Manual API Test

```bash
# Generate video
curl -X POST http://localhost:5001/api/v1/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Create a simple animation showing a circle",
    "enable_audio": false,
    "review_cycles": 2
  }'

# Save the job_id from response, then check status:
curl http://localhost:5001/api/v1/status/<job_id>

# Download video when finished:
curl -O http://localhost:5001/api/v1/video/<job_id>
```

## 🎯 Recommended Approach

**For Development:**
1. Install Python 3.11 via Homebrew
2. Use `python3.11` command for all scripts
3. Run API and worker in separate terminals

**For Production:**
1. Use Docker Compose
2. Scale workers as needed
3. Add nginx reverse proxy

## 📚 Next Steps

After getting Python 3.11 installed:

1. **Read Documentation**
   - `API_DOCUMENTATION.md` - Complete API reference
   - `API_README.md` - Quick start guide
   - `TESTING_GUIDE.md` - Testing instructions

2. **Test the System**
   ```bash
   python3.11 test_api_simple.py
   ```

3. **Generate Your First Video**
   ```bash
   curl -X POST http://localhost:5001/api/v1/generate \
     -H "Content-Type: application/json" \
     -d '{
       "prompt": "Explain the Pythagorean theorem with visual proof",
       "enable_audio": true,
       "review_cycles": 5
     }'
   ```

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'manim_generator'"

**Cause:** Python can't find the module

**Solution:**
```bash
# Make sure you're in the project directory
cd /Users/aadityasingh/Documents/manim-generator

# Use python3.11
python3.11 worker.py
```

### "TypeError: unsupported operand type(s) for |"

**Cause:** Using Python 3.9 instead of 3.10+

**Solution:** Install and use Python 3.11:
```bash
brew install python@3.11
python3.11 worker.py
```

### "Connection refused" to Redis

**Cause:** Redis not running

**Solution:**
```bash
brew services start redis
redis-cli ping
```

### Port 5000 already in use

**Cause:** macOS AirPlay Receiver uses port 5000

**Solution:** Use port 5001:
```bash
export API_PORT=5001
python3.11 api_server.py
```

## ✅ Verification Checklist

Before running the API, verify:

- [ ] Python 3.11 installed: `python3.11 --version`
- [ ] Redis running: `redis-cli ping`
- [ ] Dependencies installed: `python3.11 -m pip list | grep flask`
- [ ] API keys configured: `cat .env | grep API_KEY`
- [ ] In project directory: `pwd` shows `.../manim-generator`

## 🎬 You're Ready!

Once Python 3.11 is installed, the system will work perfectly with:
- ✅ Enhanced layout control
- ✅ Audio generation
- ✅ Job queue system
- ✅ Video serving
- ✅ Complete workflow

Run `python3.11 test_api_simple.py` to see it in action! 🚀
