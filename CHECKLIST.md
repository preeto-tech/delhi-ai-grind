# ✅ Setup Checklist

## Before You Start

- [ ] Read `START_HERE.md`
- [ ] Check Python version: `python3 --version` (need 3.10+)
- [ ] Check if Redis installed: `which redis-server`
- [ ] Check if Docker installed (optional): `docker --version`

## Installation Steps

### Option 1: Local Setup (Recommended for Development)

- [ ] Install Python 3.11
  ```bash
  brew install python@3.11
  python3.11 --version
  ```

- [ ] Install Redis
  ```bash
  brew install redis
  brew services start redis
  redis-cli ping  # Should return PONG
  ```

- [ ] Install Python dependencies
  ```bash
  python3.11 -m pip install flask flask-cors redis rq
  python3.11 -m pip install rich manim litellm opencv-python python-dotenv
  ```

- [ ] Install ffmpeg
  ```bash
  brew install ffmpeg
  ```

- [ ] Configure API keys
  ```bash
  cp .env.example .env
  nano .env  # Add your API keys
  ```

### Option 2: Docker Setup (Easier)

- [ ] Install Docker Desktop
  ```bash
  # Download from: https://www.docker.com/products/docker-desktop
  ```

- [ ] Configure API keys
  ```bash
  cp .env.example .env
  nano .env  # Add your API keys
  ```

- [ ] Start services
  ```bash
  docker-compose up -d
  ```

## Running the API

### Local

- [ ] Terminal 1: Start API
  ```bash
  export API_PORT=5001
  python3.11 api_server.py
  ```

- [ ] Terminal 2: Start Worker
  ```bash
  python3.11 worker.py
  ```

- [ ] Terminal 3: Test
  ```bash
  python3.11 test_api_simple.py
  ```

### Docker

- [ ] Start services
  ```bash
  docker-compose up -d
  ```

- [ ] Check logs
  ```bash
  docker-compose logs -f
  ```

- [ ] Test
  ```bash
  curl http://localhost:5000/health
  ```

## Verification

- [ ] API health check works
  ```bash
  curl http://localhost:5001/health
  ```

- [ ] Can create a job
  ```bash
  curl -X POST http://localhost:5001/api/v1/generate \
    -H "Content-Type: application/json" \
    -d '{"prompt": "Test", "review_cycles": 2}'
  ```

- [ ] Worker is processing jobs
  ```bash
  # Check worker terminal for activity
  ```

- [ ] Can download video
  ```bash
  curl -O http://localhost:5001/api/v1/video/<job_id>
  ```

## Troubleshooting

If something doesn't work:

- [ ] Check Python version: `python3.11 --version`
- [ ] Check Redis: `redis-cli ping`
- [ ] Check API keys: `cat .env | grep API_KEY`
- [ ] Check logs: `tail -f api_server.log`
- [ ] Check worker logs: `tail -f worker.log`
- [ ] Check Redis queue: `redis-cli LLEN rq:queue:manim_videos`

## Next Steps

- [ ] Read `API_DOCUMENTATION.md` for complete API reference
- [ ] Read `TESTING_GUIDE.md` for testing instructions
- [ ] Try generating a real video
- [ ] Scale workers for production
- [ ] Set up monitoring

## Quick Commands Reference

```bash
# Start Redis
brew services start redis

# Start API
export API_PORT=5001
python3.11 api_server.py

# Start Worker
python3.11 worker.py

# Test
python3.11 test_api_simple.py

# Check health
curl http://localhost:5001/health

# Generate video
curl -X POST http://localhost:5001/api/v1/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Your prompt", "review_cycles": 5}'

# Check status
curl http://localhost:5001/api/v1/status/<job_id>

# Download video
curl -O http://localhost:5001/api/v1/video/<job_id>

# Docker
docker-compose up -d
docker-compose logs -f
docker-compose down
```

## You're Ready! 🚀

Once all checkboxes are checked, you have a fully functional API that generates perfect videos with enhanced layout control!
