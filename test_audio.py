#!/usr/bin/env python3.11
"""
Test audio generation independently before integrating with main pipeline.
"""

import os
import sys

# Setup environment
os.environ['GOOGLE_API_KEY'] = 'AIzaSyDPmULxfsxo3LdiRAVU6jpUr3Q79z47s6Y'
os.environ['OPENAI_API_KEY'] = os.getenv('OPENAI_API_KEY', '')  # Add your OpenAI key if you have one

print("🔊 Testing Audio Generation\n")

# Test 1: Check if OpenAI library is installed
print("1. Checking OpenAI library...")
try:
    from openai import OpenAI
    print("   ✓ OpenAI library installed\n")
except ImportError:
    print("   ✗ OpenAI library not installed")
    print("   Installing: pip install openai")
    os.system("python3.11 -m pip install --user openai")
    from openai import OpenAI
    print("   ✓ OpenAI library installed\n")

# Test 2: Check API key
print("2. Checking OpenAI API key...")
api_key = os.getenv('OPENAI_API_KEY')
if not api_key or api_key == '':
    print("   ✗ OPENAI_API_KEY not set in environment")
    print("\n   To enable audio:")
    print("   1. Get API key from: https://platform.openai.com/api-keys")
    print("   2. Add to .env file: OPENAI_API_KEY=your_key_here")
    print("   3. Or export: export OPENAI_API_KEY=your_key_here")
    print("\n   Skipping audio tests...\n")
    sys.exit(0)
else:
    print(f"   ✓ API key found: {api_key[:8]}...{api_key[-4:]}\n")

# Test 3: Simple TTS test
print("3. Testing Text-to-Speech...")
try:
    client = OpenAI(api_key=api_key)
    
    # Generate a short audio sample
    print("   Generating audio: 'Hello, this is a test'")
    response = client.audio.speech.create(
        model="tts-1",
        voice="alloy",
        input="Hello, this is a test of the audio generation system."
    )
    
    # Save to file
    test_audio_file = "/tmp/test_audio.mp3"
    with open(test_audio_file, "wb") as f:
        f.write(response.content)
    
    file_size = os.path.getsize(test_audio_file) / 1024
    print(f"   ✓ Audio generated: {test_audio_file} ({file_size:.1f} KB)")
    print(f"   Play with: open {test_audio_file}\n")
    
except Exception as e:
    print(f"   ✗ TTS failed: {e}\n")
    sys.exit(1)

# Test 4: Test with video scenario
print("4. Testing narration script generation...")
try:
    from litellm import completion
    
    prompt = """Generate a short narration script for this video:

Video: A simple animation showing a blue circle that grows from small to large.
Duration: 5 seconds

Respond with JSON:
{
  "narration": "Your narration text here (should fit in 5 seconds)"
}
"""
    
    response = completion(
        model="gemini/gemini-2.0-flash-exp",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    
    narration = response.choices[0].message.content
    print(f"   ✓ Generated narration:\n   {narration}\n")
    
except Exception as e:
    print(f"   ✗ Script generation failed: {e}\n")
    sys.exit(1)

# Test 5: Generate audio for the narration
print("5. Testing full audio generation...")
try:
    # Extract narration text (simple extraction)
    import json
    import re
    
    # Try to extract JSON
    json_match = re.search(r'\{.*\}', narration, re.DOTALL)
    if json_match:
        data = json.loads(json_match.group(0))
        narration_text = data.get('narration', 'This is a test narration.')
    else:
        narration_text = "This is a simple animation showing a blue circle that grows from small to large."
    
    print(f"   Narration text: {narration_text}")
    
    # Generate audio
    response = client.audio.speech.create(
        model="tts-1",
        voice="alloy",
        input=narration_text
    )
    
    final_audio_file = "/tmp/test_narration.mp3"
    with open(final_audio_file, "wb") as f:
        f.write(response.content)
    
    file_size = os.path.getsize(final_audio_file) / 1024
    print(f"   ✓ Narration audio: {final_audio_file} ({file_size:.1f} KB)")
    print(f"   Play with: open {final_audio_file}\n")
    
except Exception as e:
    print(f"   ✗ Full audio generation failed: {e}\n")
    sys.exit(1)

print("✅ All audio tests passed!")
print("\nAudio generation is working correctly.")
print("You can now enable audio in the API by setting enable_audio=true")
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
