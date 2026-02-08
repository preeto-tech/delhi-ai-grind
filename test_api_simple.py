#!/usr/bin/env python3
"""
Simple API test script that demonstrates the complete workflow.
"""

import requests
import time
import json

API_URL = "http://localhost:5001"

def test_api():
    print("🧪 Testing Manim Video Generation API\n")
    
    # Test 1: Health check
    print("Test 1: Health Check")
    try:
        response = requests.get(f"{API_URL}/health")
        if response.status_code == 200:
            print("✓ Health check passed")
            print(f"  Response: {response.json()}\n")
        else:
            print(f"✗ Health check failed: {response.status_code}\n")
            return
    except Exception as e:
        print(f"✗ Failed to connect to API: {e}\n")
        print("Make sure the API server is running on port 5001")
        return
    
    # Test 2: Generate video
    print("Test 2: Generate Video")
    prompt = """Create a simple animation explaining the Pythagorean theorem.
Show a right triangle with sides a, b, and hypotenuse c.
Display the formula a² + b² = c² with a visual proof."""
    
    payload = {
        "prompt": prompt,
        "enable_audio": True,
        "review_cycles": 3,  # Reduced for faster testing
        "manim_model": "gemini/gemini-2.5-flash",
        "review_model": "gemini/gemini-2.5-flash"
    }
    
    try:
        response = requests.post(
            f"{API_URL}/api/v1/generate",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 202:
            data = response.json()
            job_id = data["job_id"]
            print(f"✓ Job created: {job_id}")
            print(f"  Status URL: {data['status_url']}")
            print(f"  Video URL: {data['video_url']}\n")
        else:
            print(f"✗ Failed to create job: {response.status_code}")
            print(f"  Response: {response.text}\n")
            return
    except Exception as e:
        print(f"✗ Error creating job: {e}\n")
        return
    
    # Test 3: Monitor job status
    print("Test 3: Monitor Job Status")
    print(f"Job ID: {job_id}\n")
    
    max_wait = 600  # 10 minutes
    elapsed = 0
    interval = 5
    
    while elapsed < max_wait:
        try:
            response = requests.get(f"{API_URL}/api/v1/status/{job_id}")
            data = response.json()
            
            status = data.get("status", "unknown")
            progress = data.get("progress", "")
            current_step = data.get("current_step", "")
            
            print(f"Status: {status}")
            if progress:
                print(f"Progress: {progress}")
            if current_step:
                print(f"Step: {current_step}")
            
            if status == "finished":
                print("\n✓ Job completed successfully!")
                print("\nResult:")
                print(json.dumps(data.get("result", {}), indent=2))
                
                # Test 4: Download video
                print("\nTest 4: Download Video")
                video_response = requests.get(f"{API_URL}/api/v1/video/{job_id}")
                
                if video_response.status_code == 200:
                    filename = f"test_video_{job_id}.mp4"
                    with open(filename, "wb") as f:
                        f.write(video_response.content)
                    
                    import os
                    file_size = os.path.getsize(filename)
                    print(f"✓ Video downloaded: {filename}")
                    print(f"  Size: {file_size / 1024 / 1024:.2f} MB")
                    print(f"\nYou can play the video with:")
                    print(f"  open {filename}  (macOS)")
                    print(f"  xdg-open {filename}  (Linux)")
                else:
                    print(f"✗ Failed to download video: {video_response.status_code}")
                
                return
                
            elif status == "failed":
                print(f"\n✗ Job failed")
                error = data.get("error", "Unknown error")
                print(f"Error: {error}")
                return
            
            print()
            time.sleep(interval)
            elapsed += interval
            
        except Exception as e:
            print(f"✗ Error checking status: {e}\n")
            time.sleep(interval)
            elapsed += interval
    
    print("✗ Timeout waiting for job completion")

if __name__ == "__main__":
    test_api()
