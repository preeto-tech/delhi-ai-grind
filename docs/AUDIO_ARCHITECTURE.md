# Audio Generation & Synchronization Architecture

## Overview

The audio generation system provides comprehensive narration capabilities for Manim-generated videos. It includes:

1. **LLM-Powered Script Generation**: Creates scene-by-scene narration scripts that match video content
2. **Text-to-Speech (TTS)**: Converts narration text to high-quality audio using multiple providers
3. **Precise Timing Analysis**: Extracts exact scene durations from rendered videos
4. **Advanced Synchronization**: Intelligently aligns audio segments with video scenes
5. **Audio Mixing**: Combines audio track with video using ffmpeg

## Architecture Components

### 1. AudioGenerator Class (`src/manim_generator/utils/audio.py`)

The core class that orchestrates the entire audio generation pipeline.

#### Key Methods:

- **`generate_narration_script()`**: Uses LLM to analyze video code and generate scene-by-scene narration
- **`generate_audio_from_script()`**: Converts narration text to audio files using TTS
- **`extract_video_durations()`**: Uses ffprobe to get precise scene durations
- **`synchronize_and_mix_audio()`**: Main synchronization function that aligns and mixes audio

### 2. Script Generation Pipeline

```
Video Code + Scene Durations + Frames (optional)
    ↓
LLM Analysis (narration_prompt.txt)
    ↓
Structured JSON Script
    ↓
Scene-by-Scene Narration Text
```

The LLM receives:
- Original video description
- Complete Manim code
- Scene timing information (start, duration, end)
- Optional rendered frames for visual context

Output: JSON with narration text for each scene, timed to match durations.

### 3. TTS Provider System

Supports multiple TTS providers with fallback:

#### OpenAI TTS (Default)
- Models: `tts-1`, `tts-1-hd`
- Voices: `alloy`, `echo`, `fable`, `onyx`, `nova`, `shimmer`
- Requires: `OPENAI_API_KEY`

#### Google Cloud TTS
- High-quality neural voices
- Requires: `GOOGLE_APPLICATION_CREDENTIALS` or service account

#### Azure Cognitive Services
- Professional voices
- Requires: `AZURE_SPEECH_KEY`, `AZURE_SPEECH_REGION`

#### ElevenLabs
- Premium quality voices
- Requires: `ELEVENLABS_API_KEY`, `ELEVENLABS_VOICE_ID`

#### System TTS (Fallback)
- macOS: `say` command
- Linux: `espeak`
- No API key required, lower quality

### 4. Timing & Synchronization System

#### Duration Extraction
Uses `ffprobe` to extract exact durations:
```bash
ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 video.mp4
```

#### Audio Speed Adjustment
Automatically adjusts TTS audio speed to match target scene duration:
- Calculates speed factor: `current_duration / target_duration`
- Uses ffmpeg `atempo` filter (supports 0.5x to 2.0x)
- Only adjusts if difference > 5%

#### Advanced Synchronization Algorithm

The synchronization uses a sophisticated ffmpeg filter complex:

1. **Silence Padding**: Adds silence before each audio segment to match scene start times
2. **Duration Matching**: Trims audio to match exact scene durations
3. **Mixing**: Combines all segments into a continuous track

Example filter complex:
```
anullsrc=channel_layout=mono:sample_rate=44100[silence0];
[silence0]atrim=0:5.0[silence_trim0];
[0:a]atrim=0:3.5[audio0];
[silence_trim0][audio0]concat=n=2:v=0:a=1[seg0];
[seg0]acopy[out]
```

This ensures:
- Audio starts at the correct time
- Audio duration matches video scene duration
- Smooth transitions between scenes

### 5. Audio Mixing

Final step combines audio with video:
```bash
ffmpeg -i video.mp4 -i audio.wav \
  -c:v copy \          # No video re-encoding
  -c:a aac \          # AAC audio codec
  -shortest \         # Match video duration
  -map 0:v:0 \        # Video from first input
  -map 1:a:0 \        # Audio from second input
  output.mp4
```

## Workflow Integration

The audio generation is integrated into the main workflow:

```
1. Video Generation (existing)
   ↓
2. Video Rendering (existing)
   ↓
3. Audio Generation (NEW)
   ├─ Extract scene durations
   ├─ Generate narration script
   ├─ Generate TTS audio
   └─ Synchronize & mix
   ↓
4. Final Video with Audio
```

### Integration Points

1. **Workflow.finalize_output()**: Calls audio generation after video rendering
2. **AudioGenerator**: Receives video code, frames, and scene information
3. **Error Handling**: Gracefully falls back if audio generation fails

## Configuration

### Command-Line Arguments

```bash
--enable-audio              # Enable audio generation
--tts-provider openai      # TTS provider (openai/google/azure/elevenlabs/system)
--tts-voice alloy          # Voice selection (provider-specific)
--tts-model tts-1          # TTS model (provider-specific)
--audio-model gemini/...   # LLM for script generation (defaults to manim-model)
--audio-temperature 0.7    # Temperature for script generation
--audio-speed 1.0         # Audio speed multiplier
```

### Environment Variables

Required based on TTS provider:
- `OPENAI_API_KEY` (OpenAI)
- `GOOGLE_APPLICATION_CREDENTIALS` (Google Cloud)
- `AZURE_SPEECH_KEY`, `AZURE_SPEECH_REGION` (Azure)
- `ELEVENLABS_API_KEY`, `ELEVENLABS_VOICE_ID` (ElevenLabs)

## Usage Examples

### Basic Usage

```bash
python generate.py \
  --video-data "Explain the Pythagorean theorem" \
  --enable-audio \
  --tts-provider openai \
  --tts-voice alloy
```

### Advanced Configuration

```bash
python generate.py \
  --video-data "Explain quantum mechanics" \
  --enable-audio \
  --tts-provider elevenlabs \
  --tts-voice 21m00Tcm4TlvDq8ikWAM \
  --audio-model gemini/gemini-2.5-flash \
  --audio-temperature 0.8 \
  --audio-speed 1.1
```

## File Structure

Generated files are organized in the output directory:

```
output/
├── video.py                    # Manim script
├── final_video.mp4            # Final video with audio
├── audio/
│   ├── narration_script.json   # Generated script
│   ├── Scene1_narration.wav   # Per-scene audio
│   ├── Scene2_narration.wav
│   └── continuous_audio.wav    # Synchronized track
└── videos/
    └── video/
        └── 1080p60/
            ├── Scene1.mp4
            └── Scene2.mp4
```

## Technical Details

### Timing Precision

- Uses `ffprobe` for sub-second precision
- Handles fractional durations correctly
- Accounts for frame rates and codec delays

### Audio Quality

- Sample rate: 44.1kHz (CD quality)
- Channels: Stereo (2 channels)
- Format: WAV (uncompressed) → AAC (final video)
- Bitrate: Provider-dependent, typically 128-192 kbps

### Error Handling

The system includes multiple fallback mechanisms:

1. **TTS Provider Fallback**: Falls back to system TTS if API fails
2. **Simple Concatenation**: Falls back if filter complex fails
3. **Graceful Degradation**: Continues without audio if generation fails

### Performance Considerations

- TTS generation: ~1-3 seconds per scene (API-dependent)
- Audio synchronization: ~1-2 seconds (ffmpeg processing)
- Total overhead: ~5-10 seconds for typical videos

## Limitations & Future Improvements

### Current Limitations

1. **Single Language**: Currently optimized for English
2. **No Background Music**: Only narration, no music mixing
3. **Fixed Speaking Rate**: Uses standard ~150 WPM
4. **No Voice Emotion**: TTS voices are neutral

### Potential Enhancements

1. **Multi-language Support**: Detect and use appropriate TTS for different languages
2. **Dynamic Speaking Rate**: Adjust based on content complexity
3. **Background Music**: Add optional background music with ducking
4. **Voice Emotion**: Use emotional TTS for dramatic content
5. **Real-time Preview**: Preview audio before final generation
6. **Custom Scripts**: Allow user-provided narration scripts

## Troubleshooting

### Audio Not Generated

1. Check `--enable-audio` flag is set
2. Verify TTS API key is set in environment
3. Check logs for TTS provider errors
4. Ensure ffmpeg/ffprobe are installed

### Audio Out of Sync

1. Verify scene durations are extracted correctly
2. Check audio speed adjustment is working
3. Review filter complex in logs
4. Try simpler concatenation fallback

### Poor Audio Quality

1. Use higher-quality TTS model (e.g., `tts-1-hd`)
2. Try different voice
3. Adjust `--audio-speed` if speech is too fast/slow
4. Consider using ElevenLabs for premium quality

## API Reference

See `src/manim_generator/utils/audio.py` for complete API documentation.

