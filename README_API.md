# 🎬 Manim Video Generation API

> Production-grade Flask API for generating animated educational videos with AI-powered layout control

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/flask-3.1+-green.svg)](https://flask.palletsprojects.com/)
[![Redis](https://img.shields.io/badge/redis-7.0+-red.svg)](https://redis.io/)
[![Docker](https://img.shields.io/badge/docker-ready-blue.svg)](https://www.docker.com/)

## ✨ Features

- 🎨 **Enhanced Layout Control** - Prevents text overlap & out-of-screen issues
- 🔊 **Audio Narration** - AI-generated voiceover with TTS
- ⚡ **Async Processing** - Redis Queue for background jobs
- 📊 **Status Tracking** - Real-time progress monitoring
- 📹 **Direct Serving** - Download videos without external storage
- 🚀 **Scalable** - Multiple workers for parallel processing
- 🐳 **Docker Ready** - Complete containerization
- 📚 **Comprehensive Docs** - Complete guides and examples

## 🚀 Quick Start

### Prerequisites

- Python 3.10+ (3.11 recommended)
- Redis
- ffmpeg

### Installation

```bash
# Install Python 3.11
brew install python@3.11

# Install Redis
brew install redis
brew services start redis

# Install dependencies
python3.11 -m pip install flask flask-cors redis rq
python3.11 -m pip install rich manim litellm opencv-python python-dotenv

# Configure API keys
cp .env.example .env
nano .env  # Add your OPENROUTER_API_KEY and OPENAI_API_KEY
```

### Run

```bash
# Terminal 1: Start API
export API_PORT=5001
python3.11 api_server.py

# Terminal 2: Start Worker
python3.11 worker.py

# Terminal 3: Test
python3.11 test_api_simple.py
```

### Docker

```bash
# Configure .env first
nano .env

# Start everything
docker-compose up -d

# View logs
docker-compose logs -f
```

## 📡 API Usage

### Generate Video

```bash
curl -X POST http://localhost:5001/api/v1/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Explain the Pythagorean theorem with visual proof",
    "enable_audio": true,
    "review_cycles": 5
  }'
```

### Check Status

```bash
curl http://localhost:5001/api/v1/status/<job_id>
```

### Download Video

```bash
curl -O http://localhost:5001/api/v1/video/<job_id>
```

## 🎨 Layout Enhancement

The API includes advanced prompt engineering to prevent common layout issues:

### What Gets Fixed

✅ **Text Overlap** → Proper spacing with VGroup  
✅ **Out-of-Screen** → Safe zone positioning  
✅ **Oversized Text** → Scale limits (0.4-1.0)  
✅ **Poor Positioning** → Smart patterns  
✅ **Inconsistent Layout** → Validation rules  

### How It Works

1. User prompt → Enhanced with layout rules
2. LLM generation → Follows layout patterns
3. Execution → Renders scenes
4. Frame extraction → Captures visuals
5. Layout review → Inspects for issues
6. Automatic fixes → Corrects problems
7. Re-execution → Validates fixes
8. Repeat → 5 review cycles
9. Final video → Perfect layout

## 📚 Documentation

| Document | Description |
|----------|-------------|
| **[START_HERE.md](START_HERE.md)** | Main entry point - read this first |
| **[CHECKLIST.md](CHECKLIST.md)** | Setup checklist |
| **[QUICK_START.md](QUICK_START.md)** | Installation guide |
| **[API_DOCUMENTATION.md](API_DOCUMENTATION.md)** | Complete API reference (70+ pages) |
| **[API_README.md](API_README.md)** | Feature overview |
| **[TESTING_GUIDE.md](TESTING_GUIDE.md)** | End-to-end testing |
| **[IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)** | Architecture details |
| **[FINAL_SUMMARY.md](FINAL_SUMMARY.md)** | Complete summary |

## 🏗️ Architecture

```
Client → Flask API → Redis Queue → Workers → 
Enhanced Prompt → LLM → Manim Code → Execution → 
Review Cycles (5x) → Audio → Final Video → Client Download
```

## 📊 Performance

- **Generation Time:** 2-5 minutes per video
- **Review Cycles:** 5 iterations for best quality
- **Throughput:** 12-30 videos/hour (single worker)
- **Scalability:** 48-120 videos/hour (4 workers)

## 🔧 Configuration

### Environment Variables

```bash
# API Keys (Required)
OPENROUTER_API_KEY=your_key
OPENAI_API_KEY=your_key  # For TTS

# Redis (Optional)
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0

# API (Optional)
API_PORT=5001
VIDEO_RETENTION_HOURS=24
```

### Request Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `prompt` | string | required | Video description |
| `enable_audio` | boolean | true | Enable narration |
| `manim_model` | string | gemini/gemini-2.5-flash | Code generation model |
| `review_model` | string | gemini/gemini-2.5-flash | Review model |
| `review_cycles` | integer | 5 | Number of review iterations |
| `tts_provider` | string | openai | TTS provider |
| `tts_voice` | string | alloy | Voice selection |

## 🐛 Troubleshooting

### Python Version Error

```bash
# Install Python 3.11
brew install python@3.11
python3.11 --version
```

### Redis Connection Error

```bash
# Start Redis
brew services start redis
redis-cli ping
```

### Port Already in Use

```bash
# Use different port
export API_PORT=5002
python3.11 api_server.py
```

## 📦 Project Structure

```
manim-generator/
├── api_server.py              # Flask API server
├── worker.py                  # RQ worker
├── docker-compose.yml         # Docker setup
├── requirements-api.txt       # Dependencies
├── prompts/
│   ├── layout_enhanced_init_prompt.txt
│   └── layout_review_prompt.txt
├── generated_videos/          # Video storage
└── docs/                      # Documentation
```

## 🎯 What Makes This Special

### 1. Layout Intelligence
Automatically prevents text overlap and out-of-screen issues through:
- Detailed layout rules
- Safe zone enforcement
- Smart positioning patterns
- Visual inspection
- Automatic fixes

### 2. Production Ready
- Async job processing
- Status tracking
- Error handling
- Automatic cleanup
- Scalable architecture

### 3. Complete Workflow
- Code generation
- Execution
- 5 review cycles
- Audio narration
- Final rendering
- Direct serving

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Additional TTS providers
- More layout patterns
- Performance optimizations
- Additional features

## 📄 License

MIT License - See LICENSE file for details

## 🙏 Acknowledgments

- [Manim Community](https://www.manim.community/) - Animation engine
- [LiteLLM](https://github.com/BerriAI/litellm) - LLM integration
- [Redis Queue](https://python-rq.org/) - Job processing
- [Flask](https://flask.palletsprojects.com/) - Web framework

## 📞 Support

- 📖 Read the [documentation](API_DOCUMENTATION.md)
- 🐛 Check [troubleshooting guide](QUICK_START.md#troubleshooting)
- 💬 Review [testing guide](TESTING_GUIDE.md)

---

**Ready to start?** Read [START_HERE.md](START_HERE.md) 🚀
