# Manim Video Generation API Documentation

## Overview

Production-grade REST API for generating animated educational videos using Manim with AI-powered code generation and audio narration.

### Key Features

- ✅ **Async Job Processing**: Redis Queue (RQ) for background processing
- ✅ **Enhanced Layout Control**: Advanced prompt engineering to prevent text overlap and out-of-screen issues
- ✅ **Audio Generation**: AI-generated narration with TTS
- ✅ **Job Status Tracking**: Real-time progress monitoring
- ✅ **Video Serving**: Direct video download without external storage
- ✅ **Automatic Cleanup**: Configurable video retention period
- ✅ **Scalable**: Multiple workers for parallel processing
- ✅ **Docker Support**: Easy deployment with docker-compose

## Architecture

```
Client Request
    ↓
Flask API Server (Port 5000)
    ↓
Redis Queue (Job Queue)
    ↓
RQ Workers (2+ instances)
    ↓
Enhanced Prompt → LLM → Manim Code → Execution → Review Cycles → Final Video
    ↓
Video Storage (Local filesystem)
    ↓
Client Download
```

### Components

1. **API Server** (`api_server.py`): Flask REST API
2. **Worker** (`worker.py`): RQ worker for video generation
3. **Redis**: Job queue and status storage
4. **Enhanced Prompts**: Layout-aware prompt engineering
5. **Video Storage**: Local filesystem with automatic cleanup

## Installation

### Quick Setup

```bash
# Run automated setup
./setup_api.sh

# Edit .env file with your API keys
nano .env

# Start Redis (if not running)
brew services start redis  # macOS
# or
sudo systemctl start redis-server  # Linux
```

### Manual Setup

```bash
# Install system dependencies
brew install redis ffmpeg  # macOS
# or
sudo apt-get install redis-server ffmpeg  # Linux

# Install Python dependencies
pip install -r requirements-api.txt

# Configure environment
cp .env.example .env
nano .env  # Add your API keys

# Create directories
mkdir -p generated_videos output
```

### Docker Setup

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

## Running the API

### Option 1: Local Development

```bash
# Terminal 1: Start API server
./run_api.sh

# Terminal 2: Start workers
./run_worker.sh

# Terminal 3: Test API
./test_api.sh
```

### Option 2: Docker

```bash
docker-compose up -d
```

## API Endpoints

### 1. Health Check

**GET** `/health`

Check API and Redis connectivity.

**Response:**
```json
{
  "status": "healthy",
  "redis": "connected",
  "queue_size": 3
}
```

### 2. Generate Video

**POST** `/api/v1/generate`

Create a new video generation job.

**Request Body:**
```json
{
  "prompt": "Create an animation explaining the Pythagorean theorem",
  "enable_audio": true,
  "manim_model": "gemini/gemini-2.5-flash",
  "review_model": "gemini/gemini-2.5-flash",
  "review_cycles": 5,
  "tts_provider": "openai",
  "tts_voice": "alloy",
  "tts_model": "tts-1",
  "audio_speed": 1.0
}
```

**Parameters:**

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `prompt` | string | Yes | - | Video description/topic |
| `enable_audio` | boolean | No | true | Enable audio narration |
| `manim_model` | string | No | gemini/gemini-2.5-flash | LLM for code generation |
| `review_model` | string | No | gemini/gemini-2.5-flash | LLM for code review |
| `review_cycles` | integer | No | 5 | Number of review iterations |
| `tts_provider` | string | No | openai | TTS provider (openai/google/azure/elevenlabs) |
| `tts_voice` | string | No | alloy | Voice selection |
| `tts_model` | string | No | tts-1 | TTS model |
| `audio_speed` | float | No | 1.0 | Audio speed multiplier |

**Response (202 Accepted):**
```json
{
  "job_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "queued",
  "message": "Video generation started",
  "status_url": "/api/v1/status/550e8400-e29b-41d4-a716-446655440000",
  "video_url": "/api/v1/video/550e8400-e29b-41d4-a716-446655440000"
}
```

### 3. Check Job Status

**GET** `/api/v1/status/<job_id>`

Get current status of a video generation job.

**Response:**
```json
{
  "job_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "started",
  "progress": "Executing initial code",
  "current_step": "initial_execution",
  "created_at": "2025-01-15T10:30:00",
  "started_at": "2025-01-15T10:30:05",
  "ended_at": null
}
```

**Status Values:**
- `queued`: Job is waiting in queue
- `started`: Job is being processed
- `finished`: Job completed successfully
- `failed`: Job failed with error

**When Finished:**
```json
{
  "job_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "finished",
  "result": {
    "video_path": "/path/to/video.mp4",
    "success": true,
    "duration_seconds": 245.3,
    "stats": {
      "review_cycles": 5,
      "total_executions": 6,
      "successful_executions": 5
    },
    "usage": {
      "total_tokens": 15420,
      "total_cost_usd": 0.0234
    }
  },
  "video_url": "/api/v1/video/550e8400-e29b-41d4-a716-446655440000",
  "created_at": "2025-01-15T10:30:00",
  "started_at": "2025-01-15T10:30:05",
  "ended_at": "2025-01-15T10:34:10"
}
```

### 4. Download Video

**GET** `/api/v1/video/<job_id>`

Download the generated video file.

**Response:**
- **202 Accepted**: Video not ready yet (returns status JSON)
- **200 OK**: Video file (video/mp4)
- **404 Not Found**: Video not found or generation failed

**Example:**
```bash
curl -O http://localhost:5000/api/v1/video/550e8400-e29b-41d4-a716-446655440000
```

### 5. List Jobs

**GET** `/api/v1/jobs?status=<status>&limit=<limit>`

List all jobs with optional filtering.

**Query Parameters:**
- `status`: Filter by status (queued/started/finished/failed)
- `limit`: Maximum number of jobs to return (default: 50)

**Response:**
```json
{
  "jobs": [
    {
      "job_id": "550e8400-e29b-41d4-a716-446655440000",
      "status": "finished",
      "created_at": "2025-01-15T10:30:00",
      "started_at": "2025-01-15T10:30:05",
      "ended_at": "2025-01-15T10:34:10"
    }
  ],
  "count": 1
}
```

### 6. Cleanup Old Videos

**POST** `/api/v1/cleanup`

Manually trigger cleanup of old videos (older than retention period).

**Response:**
```json
{
  "message": "Cleanup completed successfully"
}
```

## Usage Examples

### Python Client

```python
import requests
import time

API_URL = "http://localhost:5000"

# 1. Create video generation job
response = requests.post(f"{API_URL}/api/v1/generate", json={
    "prompt": "Explain the concept of neural networks with visual examples",
    "enable_audio": True,
    "review_cycles": 5
})

job_id = response.json()["job_id"]
print(f"Job created: {job_id}")

# 2. Poll for completion
while True:
    status_response = requests.get(f"{API_URL}/api/v1/status/{job_id}")
    status_data = status_response.json()
    
    print(f"Status: {status_data['status']}")
    
    if status_data["status"] == "finished":
        print("Video ready!")
        break
    elif status_data["status"] == "failed":
        print(f"Failed: {status_data.get('error')}")
        break
    
    time.sleep(5)

# 3. Download video
video_response = requests.get(f"{API_URL}/api/v1/video/{job_id}")
with open(f"video_{job_id}.mp4", "wb") as f:
    f.write(video_response.content)

print("Video downloaded!")
```

### cURL Examples

```bash
# Generate video
curl -X POST http://localhost:5000/api/v1/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Explain quantum entanglement with animations",
    "enable_audio": true,
    "review_cycles": 5
  }'

# Check status
curl http://localhost:5000/api/v1/status/<job_id>

# Download video
curl -O http://localhost:5000/api/v1/video/<job_id>

# List all finished jobs
curl "http://localhost:5000/api/v1/jobs?status=finished&limit=10"
```

### JavaScript/Node.js Client

```javascript
const axios = require('axios');

const API_URL = 'http://localhost:5000';

async function generateVideo(prompt) {
  // Create job
  const createResponse = await axios.post(`${API_URL}/api/v1/generate`, {
    prompt: prompt,
    enable_audio: true,
    review_cycles: 5
  });
  
  const jobId = createResponse.data.job_id;
  console.log(`Job created: ${jobId}`);
  
  // Poll for completion
  while (true) {
    const statusResponse = await axios.get(`${API_URL}/api/v1/status/${jobId}`);
    const status = statusResponse.data.status;
    
    console.log(`Status: ${status}`);
    
    if (status === 'finished') {
      console.log('Video ready!');
      
      // Download video
      const videoResponse = await axios.get(
        `${API_URL}/api/v1/video/${jobId}`,
        { responseType: 'arraybuffer' }
      );
      
      require('fs').writeFileSync(`video_${jobId}.mp4`, videoResponse.data);
      console.log('Video downloaded!');
      break;
    } else if (status === 'failed') {
      console.error('Generation failed');
      break;
    }
    
    await new Promise(resolve => setTimeout(resolve, 5000));
  }
}

generateVideo('Explain the theory of relativity with animations');
```

## Enhanced Layout Control

The API includes advanced prompt engineering to prevent common layout issues:

### Automatic Fixes

1. **Text Overlap Prevention**
   - Enforces minimum spacing between elements
   - Uses VGroup with proper buff values
   - Validates positioning before rendering

2. **Out-of-Screen Prevention**
   - Enforces safe zones (x: -6 to +6, y: -3.5 to +3.5)
   - Uses .to_edge() for titles
   - Validates all coordinates

3. **Text Scaling**
   - Limits scale to 0.4-1.0 range
   - Automatically scales down oversized text
   - Splits long text into multiple lines

4. **Smart Positioning**
   - Title zone: y = 2.8 to 3.5
   - Content zone: y = -3.0 to 2.5
   - Proper margins and spacing

### Review Process

The API uses a specialized layout-aware review prompt that:
- Inspects rendered frames for visual issues
- Detects text overlap and out-of-screen problems
- Provides specific code fixes
- Prioritizes layout issues over other improvements

## Configuration

### Environment Variables

Create a `.env` file:

```bash
# API Keys
OPENROUTER_API_KEY=your_openrouter_key
OPENAI_API_KEY=your_openai_key  # For TTS

# Redis Configuration
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0

# API Configuration
API_PORT=5000
FLASK_DEBUG=False

# Video Retention
VIDEO_RETENTION_HOURS=24
```

### Docker Environment

For Docker deployment, create a `.env` file in the project root:

```bash
OPENROUTER_API_KEY=your_key
OPENAI_API_KEY=your_key
VIDEO_RETENTION_HOURS=24
```

## Monitoring & Debugging

### View Worker Logs

```bash
# Local
tail -f worker.log

# Docker
docker-compose logs -f worker
```

### View API Logs

```bash
# Local
tail -f api.log

# Docker
docker-compose logs -f api
```

### Redis Monitoring

```bash
# Connect to Redis CLI
redis-cli

# View queue length
LLEN rq:queue:manim_videos

# View all keys
KEYS *

# View job details
HGETALL rq:job:<job_id>
```

### Check Queue Status

```bash
# Python
python3 -c "from redis import Redis; from rq import Queue; q = Queue('manim_videos', connection=Redis()); print(f'Queue size: {len(q)}')"
```

## Performance Tuning

### Worker Scaling

```bash
# Run multiple workers locally
for i in {1..4}; do
  python3 -m rq.cli worker manim_videos --url redis://localhost:6379/0 &
done

# Or with Docker
docker-compose up --scale worker=4
```

### Timeout Configuration

Adjust timeouts in `api_server.py`:

```python
job = job_queue.enqueue(
    'worker.generate_video_task',
    config,
    job_timeout='30m',  # Increase for complex videos
    result_ttl=VIDEO_RETENTION_HOURS * 3600
)
```

### Memory Optimization

For large-scale deployments:

```bash
# Increase Redis memory limit
redis-cli CONFIG SET maxmemory 2gb
redis-cli CONFIG SET maxmemory-policy allkeys-lru
```

## Troubleshooting

### Common Issues

**1. Redis Connection Error**
```bash
# Check if Redis is running
redis-cli ping

# Start Redis
brew services start redis  # macOS
sudo systemctl start redis-server  # Linux
```

**2. Worker Not Processing Jobs**
```bash
# Check worker logs
docker-compose logs worker

# Restart workers
docker-compose restart worker
```

**3. Video Generation Fails**
```bash
# Check API keys in .env
cat .env | grep API_KEY

# Check worker logs for errors
tail -f worker.log
```

**4. Out of Memory**
```bash
# Reduce number of workers
docker-compose up --scale worker=1

# Increase system memory or use swap
```

## Security Considerations

1. **API Keys**: Never commit `.env` file to version control
2. **Rate Limiting**: Implement rate limiting for production
3. **Authentication**: Add API authentication for public deployments
4. **Input Validation**: Prompt length and content validation
5. **File Cleanup**: Automatic cleanup prevents disk space issues

## Production Deployment

### Recommended Setup

```yaml
# docker-compose.prod.yml
version: '3.8'

services:
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - api

  redis:
    image: redis:7-alpine
    volumes:
      - redis_data:/data
    command: redis-server --appendonly yes --maxmemory 2gb

  api:
    build: .
    environment:
      - REDIS_HOST=redis
      - WORKERS=4
    deploy:
      replicas: 2

  worker:
    build: .
    deploy:
      replicas: 4
```

### Monitoring

Use tools like:
- **Prometheus**: Metrics collection
- **Grafana**: Visualization
- **Sentry**: Error tracking
- **RQ Dashboard**: Queue monitoring

## API Limits

- **Max Prompt Length**: 10,000 characters
- **Max Request Size**: 16MB
- **Job Timeout**: 30 minutes
- **Video Retention**: 24 hours (configurable)
- **Concurrent Jobs**: Limited by worker count

## Support

For issues or questions:
1. Check logs: `docker-compose logs`
2. Review API documentation
3. Check Redis queue status
4. Verify environment configuration

## License

MIT License - See LICENSE file for details
