#!/usr/bin/env python3.11
"""
Test audio generation using system TTS (macOS 'say' command).
No API key needed!
"""

import os
import subprocess
import sys

print("🔊 Testing Audio Generation (System TTS)\n")

# Test 1: Check if we're on macOS
print("1. Checking system...")
if sys.platform != 'darwin':
    print("   ✗ This test requires macOS")
    print("   For Linux, install espeak: sudo apt-get install espeak")
    sys.exit(1)
print("   ✓ macOS detected\n")

# Test 2: Check if 'say' command exists
print("2. Checking 'say' command...")
try:
    result = subprocess.run(['which', 'say'], capture_output=True, text=True)
    if result.returncode == 0:
        print(f"   ✓ Found: {result.stdout.strip()}\n")
    else:
        print("   ✗ 'say' command not found")
        sys.exit(1)
except Exception as e:
    print(f"   ✗ Error: {e}")
    sys.exit(1)

# Test 3: Generate simple audio
print("3. Generating test audio...")
try:
    text = "Hello, this is a test of the audio generation system."
    output_file = "/tmp/test_audio.aiff"
    
    # Use macOS 'say' command
    subprocess.run(
        ['say', '-v', 'Samantha', text, '-o', output_file],
        check=True,
        capture_output=True
    )
    
    file_size = os.path.getsize(output_file) / 1024
    print(f"   ✓ Audio generated: {output_file} ({file_size:.1f} KB)")
    print(f"   Play with: open {output_file}\n")
    
except Exception as e:
    print(f"   ✗ Audio generation failed: {e}\n")
    sys.exit(1)

# Test 4: Convert to WAV format (needed for video mixing)
print("4. Converting to WAV format...")
try:
    wav_file = "/tmp/test_audio.wav"
    
    subprocess.run(
        ['ffmpeg', '-i', output_file, '-y', wav_file],
        check=True,
        capture_output=True
    )
    
    file_size = os.path.getsize(wav_file) / 1024
    print(f"   ✓ WAV file: {wav_file} ({file_size:.1f} KB)\n")
    
except Exception as e:
    print(f"   ✗ Conversion failed: {e}")
    print("   Make sure ffmpeg is installed: brew install ffmpeg\n")
    sys.exit(1)

# Test 5: Generate narration for a video scenario
print("5. Testing video narration scenario...")
try:
    narration = "This animation shows a blue circle that grows from small to large, demonstrating the concept of scaling in Manim."
    
    narration_file = "/tmp/test_narration.aiff"
    narration_wav = "/tmp/test_narration.wav"
    
    # Generate audio
    subprocess.run(
        ['say', '-v', 'Samantha', narration, '-o', narration_file],
        check=True,
        capture_output=True
    )
    
    # Convert to WAV
    subprocess.run(
        ['ffmpeg', '-i', narration_file, '-y', narration_wav],
        check=True,
        capture_output=True
    )
    
    file_size = os.path.getsize(narration_wav) / 1024
    print(f"   ✓ Narration audio: {narration_wav} ({file_size:.1f} KB)")
    print(f"   Play with: open {narration_wav}\n")
    
except Exception as e:
    print(f"   ✗ Narration generation failed: {e}\n")
    sys.exit(1)

print("✅ All audio tests passed!")
print("\nSystem TTS is working correctly.")
print("Audio can be generated without API keys using macOS 'say' command.")
print("\nTo enable audio in API:")
print("1. Set enable_audio=true in request")
print("2. Set tts_provider='system' (or leave default)")
print("\nExample API call:")
print("""
curl -X POST http://localhost:5002/api/v1/generate \\
  -H "Content-Type: application/json" \\
  -d '{
    "prompt": "Create a simple circle animation",
    "enable_audio": true,
    "review_cycles": 2
  }'
""")
