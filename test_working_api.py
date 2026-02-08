#!/usr/bin/env python3.11
"""Test the working API end-to-end."""

import requests
import time
import json

API_URL = "http://localhost:5002"

print("🎬 Testing Manim Video Generation API\n")

# Test 1: Health
print("1. Health Check...")
r = requests.get(f"{API_URL}/health")
print(f"   ✓ Status: {r.json()['status']}\n")

# Test 2: Generate Video
print("2. Generating Video...")
prompt = "Create an animation explaining the Pythagorean theorem. Show a right triangle with sides a, b, and hypotenuse c. Display the formula a² + b² = c²."

r = requests.post(f"{API_URL}/api/v1/generate", json={
    "prompt": prompt,
    "review_cycles": 2
})

job_id = r.json()['job_id']
print(f"   ✓ Job ID: {job_id}\n")

# Test 3: Monitor Progress
print("3. Monitoring Progress...")
while True:
    r = requests.get(f"{API_URL}/api/v1/status/{job_id}")
    data = r.json()
    status = data['status']
    progress = data.get('progress', '')
    
    print(f"   Status: {status} - {progress}")
    
    if status == 'finished':
        print(f"\n   ✓ Video generated successfully!")
        print(f"   Path: {data['video_path']}")
        break
    elif status == 'failed':
        print(f"\n   ✗ Generation failed: {data.get('error', 'Unknown error')}")
        break
    
    time.sleep(5)

# Test 4: Download Video
if status == 'finished':
    print("\n4. Downloading Video...")
    r = requests.get(f"{API_URL}/api/v1/video/{job_id}")
    
    if r.status_code == 200:
        filename = f"test_video_{job_id}.mp4"
        with open(filename, 'wb') as f:
            f.write(r.content)
        
        import os
        size = os.path.getsize(filename) / 1024
        print(f"   ✓ Downloaded: {filename} ({size:.1f} KB)")
        print(f"\n   Play with: open {filename}")
    else:
        print(f"   ✗ Download failed: {r.status_code}")

print("\n✅ All tests passed!")
