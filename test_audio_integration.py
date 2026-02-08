#!/usr/bin/env python3.11
"""
Test audio integration with the API.
"""

import requests
import time
import subprocess

API_URL = "http://localhost:5002"

print("🎬 Testing Audio Integration\n")

# Test 1: Generate video with audio
print("1. Generating video with audio...")
response = requests.post(f"{API_URL}/api/v1/generate", json={
    "prompt": "Create an animation explaining addition. Show 2 + 3 = 5 with visual blocks.",
    "enable_audio": true,
    "review_cycles": 1
})

job_id = response.json()['job_id']
print(f"   Job ID: {job_id}\n")

# Test 2: Monitor progress
print("2. Monitoring progress...")
while True:
    response = requests.get(f"{API_URL}/api/v1/status/{job_id}")
    data = response.json()
    
    print(f"   Status: {data['status']} - {data.get('progress', '')}")
    
    if data['status'] == 'finished':
        print(f"\n   ✓ Video generated!\n")
        break
    elif data['status'] == 'failed':
        print(f"\n   ✗ Failed: {data.get('error', 'Unknown')}\n")
        exit(1)
    
    time.sleep(5)

# Test 3: Check audio streams
print("3. Checking audio streams...")
video_path = data['video_path']

result = subprocess.run(
    ['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type', 
     '-of', 'default=noprint_wrappers=1:nokey=1', video_path],
    capture_output=True,
    text=True
)

streams = result.stdout.strip().split('\n')
has_video = 'video' in streams
has_audio = 'audio' in streams

print(f"   Video stream: {'✓' if has_video else '✗'}")
print(f"   Audio stream: {'✓' if has_audio else '✗'}\n")

if not has_audio:
    print("   ✗ Audio stream missing!\n")
    exit(1)

# Test 4: Download and verify
print("4. Downloading video...")
response = requests.get(f"{API_URL}/api/v1/video/{job_id}")

if response.status_code == 200:
    filename = f"test_audio_video_{job_id}.mp4"
    with open(filename, 'wb') as f:
        f.write(response.content)
    
    import os
    size = os.path.getsize(filename) / 1024
    print(f"   ✓ Downloaded: {filename} ({size:.1f} KB)")
    print(f"\n   Play with: open {filename}\n")
else:
    print(f"   ✗ Download failed: {response.status_code}\n")
    exit(1)

print("✅ All audio integration tests passed!")
print("\nAudio generation is fully working!")
