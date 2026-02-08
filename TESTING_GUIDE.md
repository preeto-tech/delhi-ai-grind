# End-to-End Testing Guide

## 🎯 Goal

Test the complete Manim Video Generation API from start to finish, verifying:
1. API server is running
2. Worker is processing jobs
3. Video generation works
4. Layout enhancements prevent issues
5. Audio generation works
6. Video can be downloaded

## 📋 Prerequisites

```bash
# Check Python version (need 3.10+)
python3 --version

# Check Redis
redis-cli ping  # Should return PONG

# Check dependencies
pip3 list | grep -E "flask|redis|rq"
```

## 🚀 Step-by-Step Testing

### Step 1: Start Redis (if not running)

```bash
# macOS
brew services start redis

# Linux
sudo systemctl start redis-server

# Verify
redis-cli ping
# Expected: PONG
```

### Step 2: Start API Server

```bash
# Terminal 1
export API_PORT=5001
python3 api_server.py

# Expected output:
# INFO - Starting Manim Video Generation API on port 5001
# INFO - Redis: localhost:6379
# * Running on http://0.0.0.0:5001
```

### Step 3: Test Health Endpoint

```bash
# Terminal 2
curl -s http://localhost:5001/health | python3 -m json.tool

# Expected output:
# {
#     "status": "healthy",
#     "redis": "connected",
#     "queue_size": 0
# }
```

### Step 4: Start Worker

```bash
# Terminal 3
python3 worker.py

# Expected output:
# INFO - Starting RQ worker for manim_videos queue
# Worker started...
```

### Step 5: Generate a Test Video

```bash
# Terminal 2 (or new terminal)
curl -X POST http://localhost:5001/api/v1/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Create a simple animation showing a circle transforming into a square. Add a title at the top saying Circle to Square. Show the transformation smoothly.",
    "enable_audio": false,
    "review_cycles": 2
  }' | python3 -m json.tool

# Expected output:
# {
#     "job_id": "550e8400-e29b-41d4-a716-446655440000",
#     "status": "queued",
#     "message": "Video generation started",
#     "status_url": "/api/v1/status/550e8400-...",
#     "video_url": "/api/v1/video/550e8400-..."
# }
```

**Save the job_id for next steps!**

### Step 6: Monitor Job Status

```bash
# Replace <job_id> with your actual job ID
JOB_ID="550e8400-e29b-41d4-a716-446655440000"

# Check status (run multiple times)
curl -s http://localhost:5001/api/v1/status/$JOB_ID | python3 -m json.tool

# Status progression:
# 1. "status": "queued"
# 2. "status": "started", "progress": "Initializing..."
# 3. "status": "started", "progress": "Generating initial code..."
# 4. "status": "started", "progress": "Executing initial code..."
# 5. "status": "started", "progress": "Review Cycle 1..."
# 6. "status": "finished", "result": {...}
```

### Step 7: Watch Worker Logs

```bash
# In Terminal 3 (worker terminal), you should see:
# INFO - Starting video generation for job <job_id>
# Progress: Initializing video generation
# Progress: Enhanced prompt with layout instructions
# Progress: Configuration prepared
# Progress: Generating initial Manim code
# Progress: Executing initial code
# Progress: Starting 2 review cycles
# Progress: Finalizing and rendering video
# Progress: Video generation completed successfully
# INFO - Job <job_id> completed successfully in X minutes
```

### Step 8: Download the Video

```bash
# Once status is "finished"
curl -O http://localhost:5001/api/v1/video/$JOB_ID

# This downloads: manim_video_<job_id>.mp4

# Check file size
ls -lh manim_video_*.mp4

# Play the video
open manim_video_*.mp4  # macOS
xdg-open manim_video_*.mp4  # Linux
```

## 🧪 Automated Test Script

Use the provided test script:

```bash
python3 test_api_simple.py
```

This script will:
1. Check API health
2. Create a video generation job
3. Monitor progress
4. Download the video when complete
5. Report success/failure

## 🎨 Testing Layout Enhancements

### Test 1: Text Overlap Prevention

```bash
curl -X POST http://localhost:5001/api/v1/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Create an animation with a title at the top and 5 bullet points below it. Each bullet point should have text explaining a concept. Make sure nothing overlaps.",
    "review_cycles": 3
  }'
```

**Expected**: All text elements properly spaced, no overlap

### Test 2: Out-of-Screen Prevention

```bash
curl -X POST http://localhost:5001/api/v1/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Create an animation explaining the solar system with planet names and descriptions. Show 8 planets with their names.",
    "review_cycles": 3
  }'
```

**Expected**: All planet names and descriptions within screen bounds

### Test 3: Complex Layout

```bash
curl -X POST http://localhost:5001/api/v1/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Explain the Pythagorean theorem with: 1) A title at the top, 2) A right triangle in the center, 3) Labels for sides a, b, c, 4) The formula a² + b² = c², 5) A visual proof with squares on each side",
    "review_cycles": 5
  }'
```

**Expected**: Perfect layout with title, diagram, labels, and formula all properly positioned

## 🔊 Testing Audio Generation

```bash
curl -X POST http://localhost:5001/api/v1/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Explain how photosynthesis works in plants. Show the process step by step with clear visuals.",
    "enable_audio": true,
    "tts_provider": "openai",
    "tts_voice": "alloy",
    "review_cycles": 3
  }'
```

**Expected**: Video with synchronized narration

## 📊 Performance Testing

### Test Multiple Jobs

```bash
# Submit 3 jobs simultaneously
for i in {1..3}; do
  curl -X POST http://localhost:5001/api/v1/generate \
    -H "Content-Type: application/json" \
    -d "{
      \"prompt\": \"Create animation $i: Show a simple shape transformation\",
      \"review_cycles\": 2
    }" &
done

# Check queue size
redis-cli LLEN rq:queue:manim_videos

# List all jobs
curl -s http://localhost:5001/api/v1/jobs | python3 -m json.tool
```

### Test Worker Scaling

```bash
# Start 4 workers
for i in {1..4}; do
  python3 worker.py &
done

# Submit 10 jobs
for i in {1..10}; do
  curl -X POST http://localhost:5001/api/v1/generate \
    -H "Content-Type: application/json" \
    -d "{
      \"prompt\": \"Animation $i\",
      \"review_cycles\": 2
    }"
done

# Monitor queue
watch -n 1 'redis-cli LLEN rq:queue:manim_videos'
```

## 🐛 Debugging Failed Tests

### Check API Server Logs

```bash
tail -f api_server.log
```

### Check Worker Logs

```bash
# If running in foreground, check Terminal 3
# If running in background:
tail -f worker.log
```

### Check Redis Queue

```bash
# Queue length
redis-cli LLEN rq:queue:manim_videos

# View all keys
redis-cli KEYS "*"

# View job details
redis-cli HGETALL rq:job:<job_id>
```

### Check Generated Files

```bash
# List all generated videos
ls -la generated_videos/

# Check specific job
ls -la generated_videos/<job_id>/

# View workflow summary
cat generated_videos/<job_id>/workflow_summary.json | python3 -m json.tool
```

### Common Issues

**1. "Connection refused" error**
```bash
# Redis not running
brew services start redis
```

**2. "Module not found" error**
```bash
# Missing dependencies
pip3 install flask flask-cors redis rq
pip3 install -r requirements.txt
```

**3. "Port already in use"**
```bash
# Use different port
export API_PORT=5002
python3 api_server.py
```

**4. Worker not processing**
```bash
# Check worker is running
ps aux | grep worker.py

# Restart worker
pkill -f worker.py
python3 worker.py
```

**5. Video generation fails**
```bash
# Check API keys
cat .env | grep API_KEY

# Check worker logs for errors
tail -50 worker.log
```

## ✅ Success Criteria

After running all tests, you should have:

- ✅ API server running on port 5001
- ✅ Worker processing jobs
- ✅ Health endpoint returning "healthy"
- ✅ Jobs completing successfully
- ✅ Videos generated with proper layout
- ✅ No text overlap or out-of-screen issues
- ✅ Audio narration (if enabled)
- ✅ Videos downloadable via API
- ✅ Automatic cleanup working

## 📈 Expected Performance

- **Job Creation**: < 1 second
- **Initial Code Generation**: 10-30 seconds
- **Each Review Cycle**: 30-60 seconds
- **Audio Generation**: 20-40 seconds (if enabled)
- **Final Rendering**: 30-60 seconds
- **Total Time**: 2-5 minutes per video

## 🎯 Next Steps After Testing

1. **Scale Workers**: Add more workers for production
2. **Monitor Performance**: Set up monitoring tools
3. **Customize Prompts**: Adjust layout rules if needed
4. **Deploy**: Use Docker Compose for production
5. **Add Features**: Implement additional enhancements

## 💡 Tips

- Start with simple prompts to verify basic functionality
- Use `review_cycles: 2` for faster testing
- Enable audio only after basic tests pass
- Monitor Redis queue size during load testing
- Check logs immediately if something fails
- Keep worker terminal visible to see progress

## 🎬 You're Ready to Test!

Run through these tests to verify everything works perfectly. The system is designed to handle complex layouts and generate high-quality videos with proper positioning and optional audio narration.

Happy testing! 🚀
