#!/usr/bin/env python3.11
"""Test if Manim works on this system."""

import sys
import os

print("Testing Manim installation...")

# Test 1: Import
try:
    from manim import *
    print("✓ Manim imported successfully")
except Exception as e:
    print(f"✗ Failed to import Manim: {e}")
    sys.exit(1)

# Test 2: Create simple scene
try:
    class TestScene(Scene):
        def construct(self):
            circle = Circle()
            self.play(Create(circle))
            self.wait()
    
    print("✓ Scene class created successfully")
except Exception as e:
    print(f"✗ Failed to create scene: {e}")
    sys.exit(1)

# Test 3: Try to render (this is where it might crash)
print("\nAttempting to render a simple scene...")
print("This might take a moment...")

test_code = '''
from manim import *

class SimpleTest(Scene):
    def construct(self):
        text = Text("Hello").scale(0.8)
        self.play(Write(text))
        self.wait()
'''

# Save test code
with open('/tmp/test_manim_scene.py', 'w') as f:
    f.write(test_code)

# Try to render
import subprocess
result = subprocess.run(
    ['python3.11', '-m', 'manim', '-ql', '--media_dir', '/tmp/manim_test', '/tmp/test_manim_scene.py', 'SimpleTest'],
    capture_output=True,
    text=True,
    timeout=30
)

if result.returncode == 0:
    print("✓ Manim rendering works!")
    print("\n✅ All tests passed! Manim is working correctly.")
else:
    print(f"✗ Manim rendering failed with code {result.returncode}")
    print(f"STDOUT: {result.stdout}")
    print(f"STDERR: {result.stderr}")
    sys.exit(1)
