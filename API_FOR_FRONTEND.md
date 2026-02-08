# Manim Video Generation API - Frontend Integration Guide

## Base URL
```
http://localhost:5002
```

## Quick Start

### 1. Generate Video
```javascript
const response = await fetch('http://localhost:5002/api/v1/generate', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    prompt: "Create an animation explaining the Pythagorean theorem",
    review_cycles: 2
  })
});

const { job_id } = await response.json();
```

### 2. Poll Status
```javascript
const checkStatus = async (jobId) => {
  const response = await fetch(`http://localhost:5002/api/v1/status/${jobId}`);
  const data = await response.json();
  return data.status; // 'queued', 'started', 'finished', or 'failed'
};

// Poll every 5 seconds
const interval = setInterval(async () => {
  const status = await checkStatus(job_id);
  if (status === 'finished' || status === 'failed') {
    clearInterval(interval);
  }
}, 5000);
```

### 3. Download Video
```javascript
const downloadVideo = (jobId) => {
  window.location.href = `http://localhost:5002/api/v1/video/${jobId}`;
};
```

---

## API Endpoints

### 1. Health Check
**GET** `/health`

Check if API is running.

**Response:**
```json
{
  "status": "healthy"
}
```

---

### 2. Generate Video
**POST** `/api/v1/generate`

Create a new video generation job.

**Request Body:**
```json
{
  "prompt": "Your video description here",
  "enable_audio": false,
  "review_cycles": 2
}
```

**Parameters:**
| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `prompt` | string | Yes | - | Video description (max 10,000 chars) |
| `enable_audio` | boolean | No | false | Enable AI narration |
| `review_cycles` | integer | No | 3 | Review iterations (1-5) |

**Response (202 Accepted):**
```json
{
  "job_id": "3f6977d5-84ba-456b-a251-9b1d7d00a6d7",
  "status": "queued",
  "message": "Video generation started",
  "status_url": "/api/v1/status/3f6977d5-84ba-456b-a251-9b1d7d00a6d7",
  "video_url": "/api/v1/video/3f6977d5-84ba-456b-a251-9b1d7d00a6d7"
}
```

**Generation Time:** 1-3 minutes

---

### 3. Check Job Status
**GET** `/api/v1/status/{job_id}`

Get current status of a video generation job.

**Response:**
```json
{
  "job_id": "3f6977d5-84ba-456b-a251-9b1d7d00a6d7",
  "status": "started",
  "progress": "Review cycle 1/2",
  "created_at": "2025-11-09T04:18:34.425700",
  "prompt": "Your video description"
}
```

**Status Values:**
- `queued` - Job is waiting to start
- `started` - Job is being processed
- `finished` - Video is ready for download
- `failed` - Generation failed

**When Finished:**
```json
{
  "job_id": "3f6977d5-84ba-456b-a251-9b1d7d00a6d7",
  "status": "finished",
  "progress": "Complete",
  "video_path": "generated_videos/3f6977d5-84ba-456b-a251-9b1d7d00a6d7/final_video.mp4",
  "created_at": "2025-11-09T04:18:34.425700",
  "prompt": "Your video description"
}
```

**When Failed:**
```json
{
  "job_id": "3f6977d5-84ba-456b-a251-9b1d7d00a6d7",
  "status": "failed",
  "error": "Error message here",
  "created_at": "2025-11-09T04:18:34.425700"
}
```

**⚠️ Important:** Poll this endpoint every 5-10 seconds until status is `finished` or `failed`

---

### 4. Download Video
**GET** `/api/v1/video/{job_id}`

Download the generated video file.

**Response:**
- **200 OK** - Returns video file (video/mp4)
- **202 Accepted** - Video not ready yet
- **404 Not Found** - Job not found

**Success Response:**
- Content-Type: `video/mp4`
- Binary video file

**Not Ready Response (202):**
```json
{
  "error": "Video not ready",
  "status": "started",
  "progress": "Review cycle 1/2"
}
```

---

### 5. List All Jobs
**GET** `/api/v1/jobs`

Get list of all video generation jobs.

**Response:**
```json
{
  "jobs": [
    {
      "job_id": "3f6977d5-84ba-456b-a251-9b1d7d00a6d7",
      "status": "finished",
      "progress": "Complete",
      "created_at": "2025-11-09T04:18:34.425700",
      "prompt": "Video description",
      "video_path": "generated_videos/3f6977d5-84ba-456b-a251-9b1d7d00a6d7/final_video.mp4"
    }
  ],
  "count": 1
}
```

---

### 6. List Videos With Audio
**GET** `/api/v1/videos/with-audio`

Get all completed videos that have audio narration.

**Response:**
```json
{
  "videos": [
    {
      "id": "e1f92b69-2238-4be1-a2b3-91530b40afc8",
      "filename": "final_video.mp4",
      "size_bytes": 2936832,
      "size_mb": 2.8,
      "created_at": 1699520934.425700,
      "has_audio": true,
      "video_url": "/api/v1/stream/e1f92b69-2238-4be1-a2b3-91530b40afc8",
      "download_url": "/api/v1/video/e1f92b69-2238-4be1-a2b3-91530b40afc8"
    }
  ],
  "count": 1
}
```

**Use Cases:**
- Educational content gallery
- Videos with explanatory narration
- Audio-enabled video players

---

### 7. List Videos Without Audio
**GET** `/api/v1/videos/without-audio`

Get all completed videos that don't have audio narration.

**Response:**
```json
{
  "videos": [
    {
      "id": "3f6977d5-84ba-456b-a251-9b1d7d00a6d7",
      "filename": "final_video.mp4",
      "size_bytes": 325632,
      "size_mb": 0.31,
      "created_at": 1699520834.123456,
      "has_audio": false,
      "video_url": "/api/v1/stream/3f6977d5-84ba-456b-a251-9b1d7d00a6d7",
      "download_url": "/api/v1/video/3f6977d5-84ba-456b-a251-9b1d7d00a6d7"
    }
  ],
  "count": 1
}
```

**Use Cases:**
- Silent video gallery
- Background animations
- Quick visual previews

---

### 8. Stream Video
**GET** `/api/v1/stream/{video_id}`

Stream video directly for frontend playback (no download prompt).

**Response:**
- **200 OK** - Returns video stream (video/mp4)
- **404 Not Found** - Video not found

**Usage:**
```html
<video controls>
  <source src="http://localhost:5002/api/v1/stream/e1f92b69-2238-4be1-a2b3-91530b40afc8" type="video/mp4">
</video>
```

**Perfect for:**
- HTML5 video players
- Direct browser playback
- No download prompts

---

### 9. Delete Video
**DELETE** `/api/v1/delete/{video_id}`

Permanently delete a video and all associated files.

**Success Response (200):**
```json
{
  "message": "Video deleted successfully",
  "video_id": "e1f92b69-2238-4be1-a2b3-91530b40afc8"
}
```

**Error Response (404):**
```json
{
  "error": "Video not found"
}
```

**Error Response (500):**
```json
{
  "error": "Failed to delete video",
  "details": "Permission denied"
}
```

**⚠️ Warning:** This action is permanent and cannot be undone!

---

## Complete Frontend Example

### React Component
```jsx
import React, { useState, useEffect } from 'react';

const VideoGenerator = () => {
  const [prompt, setPrompt] = useState('');
  const [enableAudio, setEnableAudio] = useState(true);
  const [jobId, setJobId] = useState(null);
  const [status, setStatus] = useState('');
  const [progress, setProgress] = useState('');
  const [videoUrl, setVideoUrl] = useState('');
  const [audioVideos, setAudioVideos] = useState([]);
  const [silentVideos, setSilentVideos] = useState([]);

  const generateVideo = async () => {
    const response = await fetch('http://localhost:5002/api/v1/generate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        prompt: prompt,
        enable_audio: enableAudio,
        review_cycles: 2
      })
    });
    
    const data = await response.json();
    setJobId(data.job_id);
    setStatus('queued');
  };

  const loadVideos = async () => {
    // Load videos with audio
    const audioResponse = await fetch('http://localhost:5002/api/v1/videos/with-audio');
    const audioData = await audioResponse.json();
    setAudioVideos(audioData.videos);

    // Load videos without audio
    const silentResponse = await fetch('http://localhost:5002/api/v1/videos/without-audio');
    const silentData = await silentResponse.json();
    setSilentVideos(silentData.videos);
  };

  const deleteVideo = async (videoId) => {
    const response = await fetch(`http://localhost:5002/api/v1/delete/${videoId}`, {
      method: 'DELETE'
    });
    
    if (response.ok) {
      loadVideos(); // Refresh video lists
    } else {
      const error = await response.json();
      alert('Delete failed: ' + error.error);
    }
  };

  useEffect(() => {
    loadVideos(); // Load existing videos on component mount
  }, []);

  useEffect(() => {
    if (!jobId) return;

    const interval = setInterval(async () => {
      const response = await fetch(`http://localhost:5002/api/v1/status/${jobId}`);
      const data = await response.json();
      
      setStatus(data.status);
      setProgress(data.progress || '');
      
      if (data.status === 'finished') {
        setVideoUrl(`http://localhost:5002/api/v1/stream/${jobId}`);
        loadVideos(); // Refresh video lists
        clearInterval(interval);
      } else if (data.status === 'failed') {
        clearInterval(interval);
        alert('Video generation failed: ' + data.error);
      }
    }, 5000);

    return () => clearInterval(interval);
  }, [jobId]);

  return (
    <div>
      {/* Video Generation */}
      <div>
        <h2>Generate New Video</h2>
        <textarea 
          value={prompt} 
          onChange={(e) => setPrompt(e.target.value)}
          placeholder="Describe your video..."
        />
        <label>
          <input 
            type="checkbox" 
            checked={enableAudio} 
            onChange={(e) => setEnableAudio(e.target.checked)}
          />
          Enable Audio Narration
        </label>
        <button onClick={generateVideo}>Generate Video</button>
        
        {status && (
          <div>
            <p>Status: {status}</p>
            <p>Progress: {progress}</p>
          </div>
        )}
        
        {videoUrl && (
          <div>
            <video src={videoUrl} controls width="640" />
            <a href={videoUrl.replace('/stream/', '/video/')} download>Download Video</a>
          </div>
        )}
      </div>

      {/* Videos with Audio */}
      <div>
        <h2>Videos with Audio ({audioVideos.length})</h2>
        {audioVideos.map(video => (
          <div key={video.id}>
            <video src={`http://localhost:5002${video.video_url}`} controls width="320" />
            <p>Size: {video.size_mb}MB</p>
            <button onClick={() => deleteVideo(video.id)}>Delete</button>
          </div>
        ))}
      </div>

      {/* Videos without Audio */}
      <div>
        <h2>Silent Videos ({silentVideos.length})</h2>
        {silentVideos.map(video => (
          <div key={video.id}>
            <video src={`http://localhost:5002${video.video_url}`} controls width="320" />
            <p>Size: {video.size_mb}MB</p>
            <button onClick={() => deleteVideo(video.id)}>Delete</button>
          </div>
        ))}
      </div>
    </div>
  );
};
```

### Vanilla JavaScript
```javascript
// Generate video
async function generateVideo(prompt, enableAudio = true) {
  const response = await fetch('http://localhost:5002/api/v1/generate', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ 
      prompt, 
      enable_audio: enableAudio,
      review_cycles: 2 
    })
  });
  
  const { job_id } = await response.json();
  return job_id;
}

// Load video galleries
async function loadVideoGalleries() {
  // Load videos with audio
  const audioResponse = await fetch('http://localhost:5002/api/v1/videos/with-audio');
  const audioVideos = await audioResponse.json();
  
  // Load videos without audio
  const silentResponse = await fetch('http://localhost:5002/api/v1/videos/without-audio');
  const silentVideos = await silentResponse.json();
  
  return { audioVideos: audioVideos.videos, silentVideos: silentVideos.videos };
}

// Delete video
async function deleteVideo(videoId) {
  const response = await fetch(`http://localhost:5002/api/v1/delete/${videoId}`, {
    method: 'DELETE'
  });
  
  if (response.ok) {
    const result = await response.json();
    console.log('Video deleted:', result.message);
    return true;
  } else {
    const error = await response.json();
    console.error('Delete failed:', error.error);
    return false;
  }
}

// Poll status
async function pollStatus(jobId, callback) {
  const interval = setInterval(async () => {
    const response = await fetch(`http://localhost:5002/api/v1/status/${jobId}`);
    const data = await response.json();
    
    callback(data);
    
    if (data.status === 'finished' || data.status === 'failed') {
      clearInterval(interval);
    }
  }, 5000);
}

// Create video gallery
function createVideoGallery(videos, containerId, title) {
  const container = document.getElementById(containerId);
  container.innerHTML = `<h2>${title} (${videos.length})</h2>`;
  
  videos.forEach(video => {
    const videoDiv = document.createElement('div');
    videoDiv.innerHTML = `
      <video controls width="320">
        <source src="http://localhost:5002${video.video_url}" type="video/mp4">
      </video>
      <p>Size: ${video.size_mb}MB | Audio: ${video.has_audio ? 'Yes' : 'No'}</p>
      <button onclick="deleteVideoAndRefresh('${video.id}')">Delete</button>
    `;
    container.appendChild(videoDiv);
  });
}

// Delete video and refresh gallery
async function deleteVideoAndRefresh(videoId) {
  if (await deleteVideo(videoId)) {
    const { audioVideos, silentVideos } = await loadVideoGalleries();
    createVideoGallery(audioVideos, 'audio-videos', 'Videos with Audio');
    createVideoGallery(silentVideos, 'silent-videos', 'Silent Videos');
  }
}

// Usage
const jobId = await generateVideo('Create a simple circle animation', true);

pollStatus(jobId, (data) => {
  console.log('Status:', data.status, 'Progress:', data.progress);
  
  if (data.status === 'finished') {
    const videoUrl = `http://localhost:5002/api/v1/stream/${jobId}`;
    document.getElementById('video').src = videoUrl;
    
    // Refresh galleries
    loadVideoGalleries().then(({ audioVideos, silentVideos }) => {
      createVideoGallery(audioVideos, 'audio-videos', 'Videos with Audio');
      createVideoGallery(silentVideos, 'silent-videos', 'Silent Videos');
    });
  }
});

// Initialize galleries on page load
loadVideoGalleries().then(({ audioVideos, silentVideos }) => {
  createVideoGallery(audioVideos, 'audio-videos', 'Videos with Audio');
  createVideoGallery(silentVideos, 'silent-videos', 'Silent Videos');
});
```

---

## Error Handling

### HTTP Status Codes
- `200 OK` - Request successful
- `202 Accepted` - Job created/video not ready yet
- `400 Bad Request` - Invalid request (missing prompt, etc.)
- `404 Not Found` - Job not found
- `500 Internal Server Error` - Server error

### Error Response Format
```json
{
  "error": "Error message here"
}
```

---

## Best Practices

1. **Polling Interval**: Poll status every 5-10 seconds (not faster)
2. **Timeout**: Set a timeout of 5 minutes for video generation
3. **Error Handling**: Always handle failed status and show error to user
4. **Loading State**: Show progress to user during generation
5. **Video Preview**: Use HTML5 `<video>` tag to preview generated videos

---

## Testing

### cURL Examples
```bash
# Generate video with audio
curl -X POST http://localhost:5002/api/v1/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Explain quantum entanglement", "enable_audio": true, "review_cycles": 2}'

# Generate video without audio
curl -X POST http://localhost:5002/api/v1/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Create a circle animation", "enable_audio": false, "review_cycles": 2}'

# Check status
curl http://localhost:5002/api/v1/status/{job_id}

# Download video
curl -O http://localhost:5002/api/v1/video/{job_id}

# List videos with audio
curl http://localhost:5002/api/v1/videos/with-audio

# List videos without audio
curl http://localhost:5002/api/v1/videos/without-audio

# Stream video (for browser playback)
curl http://localhost:5002/api/v1/stream/{video_id}

# Delete video
curl -X DELETE http://localhost:5002/api/v1/delete/{video_id}
```

---

## Postman Collection

Import the `Manim_Video_API.postman_collection.json` file into Postman for easy testing.

**Variables to set:**
- `base_url`: `http://localhost:5002`
- `job_id`: Paste job ID from generate response

---

## Support

For issues or questions, check the API logs or contact the backend team.
