"""Advanced audio generation and synchronization system for Manim videos.

This module provides comprehensive audio generation capabilities including:
- LLM-powered narration script generation (scene-by-scene)
- Text-to-Speech (TTS) conversion with multiple provider support
- Precise video duration extraction and timing analysis
- Intelligent audio synchronization with video scenes
- Audio mixing and final video composition
"""

import json
import logging
import os
import subprocess
from typing import Any

from rich.console import Console

from manim_generator.console import get_response_with_status
from manim_generator.utils.parsing import extract_scene_class_names
from manim_generator.utils.prompt import format_prompt

logger = logging.getLogger(__name__)


class AudioGenerator:
    """Advanced audio generation and synchronization system."""

    def __init__(
        self,
        config: dict,
        console: Console,
        output_dir: str,
        video_data: str,
    ):
        """Initialize the audio generator.

        Args:
            config: Configuration dictionary with audio settings
            console: Rich console for output
            output_dir: Output directory for generated files
            video_data: Original video description/prompt
        """
        self.config = config
        self.console = console
        self.output_dir = output_dir
        self.video_data = video_data
        self.audio_dir = os.path.join(output_dir, "audio")
        os.makedirs(self.audio_dir, exist_ok=True)

        # Audio configuration
        self.tts_provider = config.get("tts_provider", "openai")  # openai, google, azure, elevenlabs
        self.tts_voice = config.get("tts_voice", "alloy")  # OpenAI: alloy, echo, fable, etc.
        self.tts_model = config.get("tts_model", "tts-1")  # OpenAI: tts-1, tts-1-hd
        self.audio_speed = config.get("audio_speed", 1.0)  # Speed multiplier
        self.enable_audio = config.get("enable_audio", True)

    def generate_narration_script(
        self, video_code: str, scene_durations: dict[str, float], frames: list | None = None
    ) -> dict[str, Any]:
        """Generate a narration script using LLM, analyzing video content and timing.

        Args:
            video_code: The Manim Python code
            scene_durations: Dictionary mapping scene names to durations in seconds
            frames: Optional list of rendered frames for visual context

        Returns:
            Dictionary with scene-by-scene narration script and metadata
        """
        if not self.enable_audio:
            return {}

        if self.config.get("headless") and hasattr(self, "headless_manager"):
            self.headless_manager.update("Generating Narration Script")
        else:
            self.console.rule("[bold magenta]Generating Narration Script", style="magenta")

        # Build scene timing information
        scene_timing_info = []
        total_duration = 0.0
        for scene_name, duration in scene_durations.items():
            scene_timing_info.append(
                {
                    "scene_name": scene_name,
                    "duration_seconds": duration,
                    "start_time": total_duration,
                    "end_time": total_duration + duration,
                }
            )
            total_duration += duration

        # Format prompt with video context
        script_prompt = format_prompt(
            "narration_prompt",
            {
                "video_data": self.video_data,
                "video_code": video_code,
                "scene_timing": json.dumps(scene_timing_info, indent=2),
                "total_duration": total_duration,
            },
        )

        messages = [
            {
                "role": "system",
                "content": "You are an expert scriptwriter specializing in educational and explanatory video narration. Create engaging, clear, and well-paced narration scripts that match the visual content.",
            },
            {"role": "user", "content": script_prompt},
        ]

        # Add frames if available for visual context
        if frames and self.config.get("vision_enabled", False):
            from manim_generator.utils.prompt import convert_frames_to_message_format

            frames_formatted = convert_frames_to_message_format(frames)
            if frames_formatted:
                messages[1]["content"] = [{"type": "text", "text": script_prompt}] + frames_formatted

        audio_model = self.config.get("audio_model") or self.config.get("manim_model")
        if not audio_model:
            logger.error("No audio model specified and manim_model not found in config")
            return {}
            
        response, usage_info, reasoning_content = get_response_with_status(
            audio_model,
            messages,
            self.config.get("audio_temperature", 0.7),
            False,  # Don't stream script generation
            "[bold magenta]Generating narration script",
            self.console,
            reasoning=self.config.get("reasoning"),
            provider=self.config.get("provider"),
            headless=self.config.get("headless", False),
            headless_manager=getattr(self, "headless_manager", None),
            max_retries=self.config.get("max_retries", 10),
            retry_backoff=self.config.get("retry_backoff", 1.5),
        )

        # Parse the response to extract scene-by-scene narration
        script_data = self._parse_narration_script(response, scene_durations)

        # Save script to file
        script_path = os.path.join(self.audio_dir, "narration_script.json")
        with open(script_path, "w", encoding="utf-8") as f:
            json.dump(script_data, f, indent=2)

        if not self.config.get("headless", False):
            self.console.print(f"[green]✓ Narration script saved to: {script_path}[/green]")

        return script_data

    def _parse_narration_script(
        self, response: str, scene_durations: dict[str, float]
    ) -> dict[str, Any]:
        """Parse LLM response to extract structured narration script.

        Args:
            response: Raw LLM response
            scene_durations: Scene duration mapping

        Returns:
            Structured script data with scene-by-scene narration
        """
        script_data = {
            "scenes": [],
            "metadata": {"total_scenes": len(scene_durations), "parsing_method": "auto"},
        }

        # Try to extract JSON from response
        import re

        json_match = re.search(r"\{.*\}", response, re.DOTALL)
        if json_match:
            try:
                parsed = json.loads(json_match.group(0))
                if isinstance(parsed, dict) and "scenes" in parsed:
                    return parsed
            except json.JSONDecodeError:
                pass

        # Fallback: Parse scene-by-scene from text
        scene_names = list(scene_durations.keys())
        current_time = 0.0

        for i, scene_name in enumerate(scene_names):
            duration = scene_durations[scene_name]

            # Try to find scene-specific narration in response
            scene_pattern = rf"(?:Scene\s+{i+1}|{scene_name}|Scene:\s*{scene_name}).*?(?=Scene\s+{i+2}|{scene_names[i+1] if i+1 < len(scene_names) else 'END'}|$)"
            match = re.search(scene_pattern, response, re.IGNORECASE | re.DOTALL)

            if match:
                narration_text = match.group(0).strip()
                # Clean up the text
                narration_text = re.sub(rf"Scene\s+{i+1}[:\-]?\s*", "", narration_text, flags=re.IGNORECASE)
                narration_text = re.sub(rf"{scene_name}[:\-]?\s*", "", narration_text, flags=re.IGNORECASE)
                narration_text = narration_text.strip()
            else:
                # Generate generic narration if not found
                narration_text = f"This scene demonstrates {scene_name.replace('_', ' ').title()}."

            script_data["scenes"].append(
                {
                    "scene_name": scene_name,
                    "narration": narration_text,
                    "start_time": current_time,
                    "duration": duration,
                    "end_time": current_time + duration,
                }
            )
            current_time += duration

        return script_data

    def generate_audio_from_script(self, script_data: dict[str, Any]) -> dict[str, str]:
        """Generate audio files from narration script using TTS.

        Args:
            script_data: Structured narration script data

        Returns:
            Dictionary mapping scene names to audio file paths
        """
        if not self.enable_audio or not script_data.get("scenes"):
            return {}

        if self.config.get("headless") and hasattr(self, "headless_manager"):
            self.headless_manager.update("Generating Audio with TTS")
        else:
            self.console.rule("[bold magenta]Generating Audio with TTS", style="magenta")

        scene_audio_files = {}

        for scene_info in script_data["scenes"]:
            scene_name = scene_info["scene_name"]
            narration = scene_info["narration"]
            duration = scene_info["duration"]

            if not narration or narration.strip() == "":
                continue

            audio_file = self._text_to_speech(narration, scene_name, duration)
            if audio_file:
                scene_audio_files[scene_name] = audio_file

        return scene_audio_files

    def _text_to_speech(self, text: str, scene_name: str, target_duration: float) -> str | None:
        """Convert text to speech using configured TTS provider.

        Args:
            text: Text to convert
            scene_name: Scene name for file naming
            target_duration: Target duration in seconds (for speed adjustment)

        Returns:
            Path to generated audio file, or None if generation failed
        """
        output_path = os.path.join(self.audio_dir, f"{scene_name}_narration.wav")

        try:
            # Handle system TTS first (it writes directly to file, returns bool)
            if self.tts_provider == "system":
                success = self._system_tts(text, output_path)
                if success and os.path.exists(output_path):
                    # Adjust speed to match target duration if needed
                    if target_duration > 0:
                        self._adjust_audio_speed(output_path, target_duration)
                    return output_path
                return None
            
            # Handle API-based TTS providers (return bytes)
            if self.tts_provider == "openai":
                audio_data = self._openai_tts(text)
            elif self.tts_provider == "google":
                audio_data = self._google_tts(text)
            elif self.tts_provider == "elevenlabs":
                audio_data = self._elevenlabs_tts(text)
            elif self.tts_provider == "azure":
                audio_data = self._azure_tts(text)
            else:
                # Unknown provider, fallback to system TTS
                logger.warning(f"Unknown TTS provider: {self.tts_provider}, falling back to system TTS")
                success = self._system_tts(text, output_path)
                if success and os.path.exists(output_path):
                    if target_duration > 0:
                        self._adjust_audio_speed(output_path, target_duration)
                    return output_path
                return None

            if not audio_data:
                return None

            # Save audio data from API-based TTS
            with open(output_path, "wb") as f:
                f.write(audio_data)

            # Adjust speed to match target duration if needed
            if target_duration > 0:
                self._adjust_audio_speed(output_path, target_duration)

            return output_path

        except Exception as e:
            logger.error(f"TTS generation failed for scene {scene_name}: {e}")
            if not self.config.get("headless", False):
                self.console.print(f"[red]Failed to generate audio for {scene_name}: {e}[/red]")
            return None

    def _openai_tts(self, text: str) -> bytes | None:
        """Generate speech using OpenAI TTS API."""
        try:
            from openai import OpenAI

            client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
            response = client.audio.speech.create(
                model=self.tts_model,
                voice=self.tts_voice,
                input=text,
            )
            return response.content
        except ImportError:
            logger.error("OpenAI library not installed. Install with: pip install openai")
            return None
        except Exception as e:
            logger.error(f"OpenAI TTS error: {e}")
            return None

    def _google_tts(self, text: str) -> bytes | None:
        """Generate speech using Google Cloud TTS."""
        try:
            from google.cloud import texttospeech

            client = texttospeech.TextToSpeechClient()
            synthesis_input = texttospeech.SynthesisInput(text=text)
            voice = texttospeech.VoiceSelectionParams(
                language_code="en-US",
                name=self.tts_voice if self.tts_voice.startswith("en-") else "en-US-Wavenet-D",
            )
            audio_config = texttospeech.AudioConfig(
                audio_encoding=texttospeech.AudioEncoding.LINEAR16
            )

            response = client.synthesize_speech(
                input=synthesis_input, voice=voice, audio_config=audio_config
            )
            return response.audio_content
        except ImportError:
            logger.error("Google Cloud TTS not installed. Install with: pip install google-cloud-texttospeech")
            return None
        except Exception as e:
            logger.error(f"Google TTS error: {e}")
            return None

    def _elevenlabs_tts(self, text: str) -> bytes | None:
        """Generate speech using ElevenLabs TTS API."""
        try:
            import requests

            api_key = os.getenv("ELEVENLABS_API_KEY")
            if not api_key:
                logger.error("ELEVENLABS_API_KEY not set")
                return None

            voice_id = os.getenv("ELEVENLABS_VOICE_ID", "21m00Tcm4TlvDq8ikWAM")  # Default voice
            url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"

            headers = {"Accept": "audio/mpeg", "Content-Type": "application/json", "xi-api-key": api_key}
            data = {"text": text, "model_id": "eleven_monolingual_v1", "voice_settings": {"stability": 0.5, "similarity_boost": 0.5}}

            response = requests.post(url, json=data, headers=headers)
            if response.status_code == 200:
                return response.content
            else:
                logger.error(f"ElevenLabs TTS error: {response.status_code} - {response.text}")
                return None
        except ImportError:
            logger.error("requests library not installed. Install with: pip install requests")
            return None
        except Exception as e:
            logger.error(f"ElevenLabs TTS error: {e}")
            return None

    def _azure_tts(self, text: str) -> bytes | None:
        """Generate speech using Azure Cognitive Services TTS."""
        try:
            import requests

            api_key = os.getenv("AZURE_SPEECH_KEY")
            region = os.getenv("AZURE_SPEECH_REGION", "eastus")

            if not api_key:
                logger.error("AZURE_SPEECH_KEY not set")
                return None

            url = f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1"
            headers = {
                "Ocp-Apim-Subscription-Key": api_key,
                "Content-Type": "application/ssml+xml",
                "X-Microsoft-OutputFormat": "audio-16khz-128kbitrate-mono-mp3",
            }

            ssml = f"""<speak version='1.0' xml:lang='en-US'>
                <voice xml:lang='en-US' name='{self.tts_voice}'>
                    {text}
                </voice>
            </speak>"""

            response = requests.post(url, headers=headers, data=ssml.encode("utf-8"))
            if response.status_code == 200:
                return response.content
            else:
                logger.error(f"Azure TTS error: {response.status_code} - {response.text}")
                return None
        except ImportError:
            logger.error("requests library not installed. Install with: pip install requests")
            return None
        except Exception as e:
            logger.error(f"Azure TTS error: {e}")
            return None

    def _system_tts(self, text: str, output_path: str) -> bool:
        """Generate speech using system TTS (macOS say, Linux espeak, etc.)."""
        try:
            import platform

            system = platform.system()
            if system == "Darwin":  # macOS
                # Use say command and convert to WAV
                temp_file = output_path.replace(".wav", ".aiff")
                subprocess.run(
                    ["say", "-v", self.tts_voice if self.tts_voice != "alloy" else "Samantha", text, "-o", temp_file],
                    check=True,
                    capture_output=True,
                )
                # Convert AIFF to WAV using ffmpeg
                subprocess.run(
                    ["ffmpeg", "-i", temp_file, "-y", output_path],
                    check=True,
                    capture_output=True,
                )
                os.remove(temp_file)
                return True
            elif system == "Linux":
                # Use espeak
                subprocess.run(
                    ["espeak", "-s", "150", "-w", output_path, text],
                    check=True,
                    capture_output=True,
                )
                return True
            else:
                logger.warning(f"System TTS not supported on {system}")
                return False
        except Exception as e:
            logger.error(f"System TTS error: {e}")
            return False

    def _adjust_audio_speed(self, audio_path: str, target_duration: float) -> None:
        """Adjust audio speed to match target duration using ffmpeg.

        Args:
            audio_path: Path to audio file
            target_duration: Target duration in seconds
        """
        try:
            # Get current audio duration
            result = subprocess.run(
                [
                    "ffprobe",
                    "-v",
                    "error",
                    "-show_entries",
                    "format=duration",
                    "-of",
                    "default=noprint_wrappers=1:nokey=1",
                    audio_path,
                ],
                capture_output=True,
                text=True,
                check=True,
            )
            current_duration = float(result.stdout.strip())

            if current_duration <= 0 or target_duration <= 0:
                return

            # Calculate speed factor
            speed_factor = current_duration / target_duration

            # Only adjust if difference is significant (>5%)
            if abs(speed_factor - 1.0) > 0.05:
                temp_path = audio_path.replace(".wav", "_temp.wav")
                # Use atempo filter (supports 0.5 to 2.0, may need multiple passes)
                if speed_factor < 0.5:
                    speed_factor = 0.5
                elif speed_factor > 2.0:
                    speed_factor = 2.0

                # Apply speed adjustment
                subprocess.run(
                    [
                        "ffmpeg",
                        "-i",
                        audio_path,
                        "-filter:a",
                        f"atempo={speed_factor}",
                        "-y",
                        temp_path,
                    ],
                    check=True,
                    capture_output=True,
                )
                os.replace(temp_path, audio_path)

        except Exception as e:
            logger.warning(f"Could not adjust audio speed: {e}")

    def extract_video_durations(self, script_file: str) -> dict[str, float]:
        """Extract duration of each scene video using ffprobe.

        Args:
            script_file: Path to Manim script file

        Returns:
            Dictionary mapping scene names to durations in seconds
        """
        # Read the script file content
        with open(script_file, 'r', encoding='utf-8') as f:
            code_content = f.read()
        
        scene_names = extract_scene_class_names(code_content)
        
        # Handle case where parsing failed
        if isinstance(scene_names, Exception):
            logger.error(f"Failed to parse scene names: {scene_names}")
            return {}
        
        durations = {}

        script_basename = os.path.splitext(os.path.basename(script_file))[0]
        quality_folder = "1080p60"
        videos_dir = os.path.join(self.output_dir, "videos", script_basename, quality_folder)

        for scene_name in scene_names:
            video_path = os.path.join(videos_dir, f"{scene_name}.mp4")
            if os.path.exists(video_path):
                try:
                    result = subprocess.run(
                        [
                            "ffprobe",
                            "-v",
                            "error",
                            "-show_entries",
                            "format=duration",
                            "-of",
                            "default=noprint_wrappers=1:nokey=1",
                            video_path,
                        ],
                        capture_output=True,
                        text=True,
                        check=True,
                    )
                    duration = float(result.stdout.strip())
                    durations[scene_name] = duration
                except Exception as e:
                    logger.warning(f"Could not extract duration for {scene_name}: {e}")
                    durations[scene_name] = 0.0
            else:
                logger.warning(f"Video file not found: {video_path}")
                durations[scene_name] = 0.0

        return durations

    def synchronize_and_mix_audio(
        self,
        video_path: str,
        scene_audio_files: dict[str, str],
        scene_durations: dict[str, float],
        script_data: dict[str, Any],
    ) -> str | None:
        """Synchronize audio segments with video and create final mixed video.

        This is the core synchronization function that:
        1. Creates a continuous audio track from scene audio files
        2. Handles timing gaps and overlaps
        3. Mixes audio with video using ffmpeg

        Args:
            video_path: Path to the video file
            scene_audio_files: Dictionary mapping scene names to audio file paths
            scene_durations: Dictionary mapping scene names to durations
            script_data: Narration script data with timing information

        Returns:
            Path to final video with audio, or None if mixing failed
        """
        if not self.enable_audio or not scene_audio_files:
            return video_path

        if self.config.get("headless") and hasattr(self, "headless_manager"):
            self.headless_manager.update("Synchronizing Audio with Video")
        else:
            self.console.rule("[bold magenta]Synchronizing Audio with Video", style="magenta")

        try:
            # Create a continuous audio track
            audio_track_path = self._create_continuous_audio_track(
                scene_audio_files, scene_durations, script_data
            )

            if not audio_track_path:
                logger.error("Failed to create continuous audio track")
                return video_path

            # Mix audio with video
            final_video_path = self._mix_audio_with_video(video_path, audio_track_path)

            return final_video_path

        except Exception as e:
            logger.error(f"Audio synchronization failed: {e}")
            if not self.config.get("headless", False):
                self.console.print(f"[red]Audio synchronization failed: {e}[/red]")
            return video_path

    def _create_continuous_audio_track(
        self,
        scene_audio_files: dict[str, str],
        scene_durations: dict[str, float],
        script_data: dict[str, Any],
    ) -> str | None:
        """Create a single continuous audio track from scene audio files.

        Uses advanced ffmpeg filter complex to precisely time audio segments
        to match video scene durations.

        Args:
            scene_audio_files: Dictionary mapping scene names to audio file paths
            scene_durations: Dictionary mapping scene names to durations
            script_data: Narration script data

        Returns:
            Path to continuous audio track file
        """
        try:
            # Strategy: Create silence-padded audio segments and mix them
            # This ensures perfect synchronization with video scenes

            scene_names = list(scene_durations.keys())

            # First pass: collect all audio files that exist
            valid_audio_files = []
            current_time = 0.0
            for scene_name in scene_names:
                if scene_name in scene_audio_files and os.path.exists(scene_audio_files[scene_name]):
                    valid_audio_files.append((scene_name, scene_audio_files[scene_name], current_time))
                    current_time += scene_durations[scene_name]
                else:
                    current_time += scene_durations[scene_name]

            if not valid_audio_files:
                return None

            # Build ffmpeg command with proper input list
            cmd = ["ffmpeg"]

            # Add all audio inputs
            for _, audio_file, _ in valid_audio_files:
                cmd.extend(["-i", audio_file])

            # Build filter complex for timing and mixing
            filter_complex_parts = []
            output_labels = []

            for idx, (scene_name, audio_file, start_time) in enumerate(valid_audio_files):
                duration = scene_durations[scene_name]

                # Get audio duration to check if we need to pad or trim
                try:
                    result = subprocess.run(
                        [
                            "ffprobe",
                            "-v",
                            "error",
                            "-show_entries",
                            "format=duration",
                            "-of",
                            "default=noprint_wrappers=1:nokey=1",
                            audio_file,
                        ],
                        capture_output=True,
                        text=True,
                        check=True,
                    )
                    audio_duration = float(result.stdout.strip())
                except Exception:
                    audio_duration = duration

                # Create filter for this audio segment
                if start_time > 0:
                    # Need to add delay (silence) before this segment
                    delay_ms = int(start_time * 1000)
                    # Create silence, then concatenate with audio
                    filter_complex_parts.append(
                        f"anullsrc=channel_layout=mono:sample_rate=44100[silence{idx}];"
                        f"[silence{idx}]atrim=0:{start_time}[silence_trim{idx}];"
                        f"[{idx}:a]atrim=0:{min(audio_duration, duration)}[audio{idx}];"
                        f"[silence_trim{idx}][audio{idx}]concat=n=2:v=0:a=1[seg{idx}]"
                    )
                else:
                    # First segment, just trim to match duration
                    filter_complex_parts.append(
                        f"[{idx}:a]atrim=0:{min(audio_duration, duration)}[seg{idx}]"
                    )

                output_labels.append(f"[seg{idx}]")

            # Mix all segments
            if len(output_labels) > 1:
                mix_inputs = "".join(output_labels)
                filter_complex_parts.append(
                    f"{mix_inputs}amix=inputs={len(output_labels)}:duration=longest:dropout_transition=2[out]"
                )
            else:
                filter_complex_parts.append(f"{output_labels[0]}acopy[out]")

            filter_complex = ";".join(filter_complex_parts)

            output_path = os.path.join(self.audio_dir, "continuous_audio.wav")

            cmd.extend(
                [
                    "-filter_complex",
                    filter_complex,
                    "-map",
                    "[out]",
                    "-ac",
                    "2",  # Stereo output
                    "-ar",
                    "44100",  # Sample rate
                    "-y",
                    output_path,
                ]
            )

            result = subprocess.run(cmd, check=True, capture_output=True, text=True)

            if os.path.exists(output_path) and os.path.getsize(output_path) > 0:
                return output_path
            else:
                logger.warning("Generated audio file is empty, falling back to simple concatenation")
                return self._simple_audio_concatenation(scene_audio_files, scene_durations)

        except subprocess.CalledProcessError as e:
            logger.error(f"FFmpeg filter complex failed: {e.stderr if e.stderr else 'Unknown error'}")
            # Fallback: simple concatenation
            return self._simple_audio_concatenation(scene_audio_files, scene_durations)
        except Exception as e:
            logger.error(f"Failed to create continuous audio track: {e}")
            # Fallback: simple concatenation
            return self._simple_audio_concatenation(scene_audio_files, scene_durations)

    def _simple_audio_concatenation(
        self, scene_audio_files: dict[str, str], scene_durations: dict[str, float]
    ) -> str | None:
        """Simple fallback: concatenate audio files with padding."""
        try:
            concat_list_path = os.path.join(self.audio_dir, "audio_concat_list.txt")
            with open(concat_list_path, "w", encoding="utf-8") as f:
                for scene_name, audio_file in scene_audio_files.items():
                    if os.path.exists(audio_file):
                        abs_path = os.path.abspath(audio_file)
                        f.write(f"file '{abs_path}'\n")

            output_path = os.path.join(self.audio_dir, "continuous_audio.wav")

            subprocess.run(
                [
                    "ffmpeg",
                    "-f",
                    "concat",
                    "-safe",
                    "0",
                    "-i",
                    concat_list_path,
                    "-y",
                    output_path,
                ],
                check=True,
                capture_output=True,
            )

            os.remove(concat_list_path)
            return output_path

        except Exception as e:
            logger.error(f"Simple audio concatenation failed: {e}")
            return None

    def _mix_audio_with_video(self, video_path: str, audio_path: str) -> str | None:
        """Mix audio track with video using ffmpeg.

        Args:
            video_path: Path to video file
            audio_path: Path to audio file

        Returns:
            Path to final video with audio
        """
        try:
            # Create output path
            base_name = os.path.splitext(video_path)[0]
            final_path = f"{base_name}_with_audio.mp4"

            # Mix audio with video
            # Use -shortest to match video length, -c:v copy to avoid re-encoding video
            subprocess.run(
                [
                    "ffmpeg",
                    "-i",
                    video_path,
                    "-i",
                    audio_path,
                    "-c:v",
                    "copy",  # Copy video stream (no re-encoding)
                    "-c:a",
                    "aac",  # Encode audio as AAC
                    "-shortest",  # Match video duration
                    "-map",
                    "0:v:0",  # Video from first input
                    "-map",
                    "1:a:0",  # Audio from second input
                    "-y",
                    final_path,
                ],
                check=True,
                capture_output=True,
            )

            # Replace original with audio version
            os.replace(final_path, video_path)

            if not self.config.get("headless", False):
                self.console.print(f"[green]✓ Audio mixed with video: {video_path}[/green]")

            return video_path

        except Exception as e:
            logger.error(f"Failed to mix audio with video: {e}")
            return video_path

