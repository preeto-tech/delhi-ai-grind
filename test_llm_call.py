#!/usr/bin/env python3
"""Test LLM call without Rich."""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

print("Testing LLM call...")

# Check if API key is loaded
api_key = os.getenv('GOOGLE_API_KEY') or os.getenv('GEMINI_API_KEY')
if api_key:
    print(f"✓ API Key loaded (length: {len(api_key)})")
else:
    print("✗ No API key found in environment!")
    print("Please add GOOGLE_API_KEY to your .env file")
    print("Get a key from: https://aistudio.google.com/app/apikey")
    exit(1)

print()

try:
    from litellm import completion
    
    # Explicitly pass the API key to litellm
    response = completion(
        model="gemini/gemini-2.5-flash",  # Correct model name!
        messages=[{"role": "user", "content": "Say hello"}],
        api_key=api_key,  # Explicitly pass the API key
        temperature=0.4
    )
    
    print(f"✓ LLM call successful!")
    print(f"Response: {response.choices[0].message.content}")
    
except Exception as e:
    print(f"✗ LLM call failed: {e}")
    print()
    print("Troubleshooting:")
    print("1. Verify your API key at: https://aistudio.google.com/app/apikey")
    print("2. Make sure it's in .env as: GOOGLE_API_KEY=your_key_here")
    print("3. Check API key has Gemini API enabled")
    print()
    import traceback
    traceback.print_exc()
