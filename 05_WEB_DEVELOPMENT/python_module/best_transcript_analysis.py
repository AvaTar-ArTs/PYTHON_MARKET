#!/usr/bin/env python3
"""
Best Transcription and Analysis Workflow
Combines the best practices from your codebase for video/audio transcription
and comprehensive content analysis using OpenAI Whisper + GPT-4.
"""

import argparse
import logging
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI
from tqdm import tqdm

# Load API keys from ~/.env.d/
env_dir = Path.home() / ".env.d"
if env_dir.exists():
    for env_file in env_dir.glob("*.env"):
        load_dotenv(env_file)

# Also load from standard locations
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class BestTranscriber:
    """Best-in-class transcription using OpenAI Whisper with retry logic."""

    def __init__(self, model="whisper-1"):
        self.model = model
        self.max_retries = 3
        self.retry_delay = 2

    def transcribe_audio(self, audio_path, language="en"):
        """
        Transcribe audio using OpenAI Whisper API with retry mechanism.
        Best practice: Includes retry logic and error handling.
        """
        for attempt in range(self.max_retries):
            try:
                with open(audio_path, "rb") as audio_file:
                    transcript = client.audio.transcriptions.create(
                        model=self.model,
                        file=audio_file,
                        response_format="verbose_json",
                        language=language,
                        timestamp_granularities=["segment"],
                    )
                logging.info(f"Transcription successful: {audio_path.name}")
                return transcript
            except Exception as e:
                if attempt < self.max_retries - 1:
                    wait_time = self.retry_delay * (attempt + 1)
                    logging.warning(
                        f"Transcription attempt {attempt + 1} failed: {e}. Retrying in {wait_time}s..."
                    )
                    time.sleep(wait_time)
                else:
                    logging.error(
                        f"Transcription failed after {self.max_retries} attempts: {e}"
                    )
                    return None
        return None

    def format_transcript(self, transcript_data):
        """Format transcript with timestamps (MM:SS format)."""
        formatted = []
        for segment in transcript_data.segments:
            start = segment["start"]
            end = segment["end"]
            text = segment["text"].strip()

            # Format timestamps as MM:SS
            start_min = int(start // 60)
            start_sec = int(start % 60)
            end_min = int(end // 60)
            end_sec = int(end % 60)

            formatted.append(
                f"{start_min:02d}:{start_sec:02d} -- {end_min:02d}:{end_sec:02d}: {text}"
            )

        return "\n".join(formatted)


class BestAnalyzer:
    """Best-in-class content analysis using GPT-4 with comprehensive prompts."""

    def __init__(self, model="gpt-4-turbo-preview"):
        self.model = model

    def analyze_content(self, transcript_text, media_name, media_type="video"):
        """
        Comprehensive content analysis using GPT-4.
        Best practice: Detailed, structured analysis covering all important aspects.
        """
        prompt = self._build_analysis_prompt(transcript_text, media_name, media_type)

        try:
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are an expert in multimedia analysis and storytelling. "
                            "Your task is to provide detailed, structured analysis of video and audio content, "
                            "focusing on themes, emotional tone, narrative structure, artistic intent, and audience impact. "
                            "Analyze how visual elements interact with audio elements to convey meaning and evoke emotions. "
                            "Highlight storytelling techniques and assess their effectiveness."
                        ),
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    },
                ],
                temperature=0.7,
                max_tokens=2000,
            )

            return response.choices[0].message.content.strip()

        except Exception as e:
            logging.error(f"Analysis error for {media_name}: {e}")
            return None

    def _build_analysis_prompt(self, transcript_text, media_name, media_type):
        """Build comprehensive analysis prompt."""
        return f"""Analyze the following {media_type} transcript for "{media_name}". Provide a detailed, comprehensive analysis covering:

1. **Central Themes and Messages**: Identify the primary ideas or messages conveyed. How do they connect to the broader narrative?

2. **Emotional Tone**: What emotions are evoked, and how are they conveyed through the combination of audio and visuals?

3. **Narrative Arc**: Describe how this content contributes to the overall story or progression. Are there key turning points or developments?

4. **Creator's Intent**: What is the likely purpose or message the creator is trying to communicate? Is it to entertain, inform, inspire, or persuade?

5. **Significant Metaphors, Symbols, and Imagery**: Highlight notable metaphors, symbols, or visual/audio motifs that enhance the narrative or emotional impact.

6. **Storytelling Techniques**: Identify specific techniques used, such as pacing, transitions, visual effects, or sound design. How do they contribute to the overall experience?

7. **Key Topics and Subjects**: What are the main topics discussed? List important concepts, people, places, or events mentioned.

8. **Audience Engagement and Impact**: Evaluate how effectively the content captures and holds attention. How well does it resonate with its intended audience?

9. **Actionable Insights**: What can be learned from this content? What are the key takeaways?

10. **Overall Effectiveness**: Summarize how these elements combine to create a cohesive, immersive, and impactful experience.

Transcript:
{transcript_text}

Provide your analysis in a clear, structured format with specific examples from the transcript."""


class BestMediaProcessor:
    """Complete workflow: extract audio -> transcribe -> analyze."""

    def __init__(self, output_dirs=None, max_file_size_mb=100, max_duration_minutes=15):
        self.output_dirs = output_dirs or {
            "audio": Path("/Users/steven/Movies/audio_temp"),
            "transcripts": Path("/Users/steven/Movies/trans"),
            "analysis": Path("/Users/steven/Movies/analysis"),
            "mp3": Path("/Users/steven/Movies/mp3"),  # For converted MP3s
        }

        # Create output directories
        for dir_path in self.output_dirs.values():
            dir_path.mkdir(parents=True, exist_ok=True)

        self.transcriber = BestTranscriber()
        self.analyzer = BestAnalyzer()
        self.max_file_size_mb = max_file_size_mb  # Convert MP4 to MP3 if larger
        self.max_duration_minutes = max_duration_minutes  # Split if longer

    def get_media_duration(self, media_path):
        """Get media duration in seconds using FFprobe."""
        try:
            cmd = [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "default=noprint_wrappers=1:nokey=1",
                str(media_path),
            ]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            return float(result.stdout.strip())
        except:
            return None

    def convert_mp4_to_mp3(self, mp4_path, mp3_path=None):
        """Convert MP4 to MP3 (for large files, process audio only)."""
        if mp3_path is None:
            mp3_path = self.output_dirs["mp3"] / f"{Path(mp4_path).stem}.mp3"

        try:
            cmd = [
                "ffmpeg",
                "-i",
                str(mp4_path),
                "-vn",  # No video
                "-acodec",
                "libmp3lame",
                "-ab",
                "192k",  # High quality audio
                "-ar",
                "44100",  # Standard sample rate
                "-y",  # Overwrite
                str(mp3_path),
            ]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            logging.info(f"Converted MP4 to MP3: {mp3_path}")
            return mp3_path
        except subprocess.CalledProcessError as e:
            logging.error(f"FFmpeg conversion error: {e.stderr}")
            return None
        except FileNotFoundError:
            logging.error("FFmpeg not found. Please install: brew install ffmpeg")
            return None

    def split_audio(self, audio_path, segment_length_seconds=900):
        """
        Split long audio file into segments.
        segment_length_seconds: Length of each segment (default: 15 minutes = 900s)
        """
        audio_path = Path(audio_path)
        segments_dir = self.output_dirs["audio"] / f"{audio_path.stem}_segments"
        segments_dir.mkdir(parents=True, exist_ok=True)

        try:
            # Use FFmpeg to split audio
            cmd = [
                "ffmpeg",
                "-i",
                str(audio_path),
                "-f",
                "segment",
                "-segment_time",
                str(segment_length_seconds),
                "-c",
                "copy",  # Copy codec (faster, no re-encoding)
                "-reset_timestamps",
                "1",
                "-y",
                str(segments_dir / f"{audio_path.stem}_%03d.mp3"),
            ]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)

            # Get list of created segments
            segments = sorted(segments_dir.glob(f"{audio_path.stem}_*.mp3"))
            logging.info(f"Split audio into {len(segments)} segments")
            return segments

        except subprocess.CalledProcessError as e:
            logging.error(f"FFmpeg split error: {e.stderr}")
            return []
        except FileNotFoundError:
            logging.error("FFmpeg not found. Please install: brew install ffmpeg")
            return []

    def extract_audio(self, media_path, audio_path):
        """Extract audio from video using FFmpeg (best practice: high quality)."""
        try:
            cmd = [
                "ffmpeg",
                "-i",
                str(media_path),
                "-vn",  # No video
                "-acodec",
                "libmp3lame",
                "-ab",
                "192k",  # High quality audio
                "-ar",
                "44100",  # Standard sample rate
                "-y",  # Overwrite
                str(audio_path),
            ]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            logging.info(f"Audio extracted: {audio_path}")
            return True
        except subprocess.CalledProcessError as e:
            logging.error(f"FFmpeg error: {e.stderr}")
            return False
        except FileNotFoundError:
            logging.error("FFmpeg not found. Please install: brew install ffmpeg")
            return False

    def process_media(
        self,
        media_path,
        force=False,
        language="en",
        convert_large_mp4=True,
        split_long_audio=True,
    ):
        """Complete workflow for a single media file."""
        media_path = Path(media_path)

        if not media_path.exists():
            logging.error(f"Media file not found: {media_path}")
            return None

        # Check if already processed
        transcript_path = (
            self.output_dirs["transcripts"] / f"{media_path.stem}_transcript.txt"
        )
        analysis_path = self.output_dirs["analysis"] / f"{media_path.stem}_analysis.txt"

        if transcript_path.exists() and analysis_path.exists() and not force:
            logging.info(
                f"Already processed (use --force to reprocess): {media_path.name}"
            )
            return {
                "transcript": transcript_path,
                "analysis": analysis_path,
                "status": "already_exists",
            }

        logging.info(f"Processing: {media_path.name}")

        # Step 1: Handle large MP4 files - convert to MP3 first
        audio_path = None
        file_size_mb = media_path.stat().st_size / (1024 * 1024)
        duration_seconds = self.get_media_duration(media_path)
        duration_minutes = duration_seconds / 60 if duration_seconds else None

        if media_path.suffix.lower() == ".mp4":
            if convert_large_mp4 and file_size_mb > self.max_file_size_mb:
                logging.info(
                    f"Large MP4 file ({file_size_mb:.1f} MB), converting to MP3 first..."
                )
                mp3_path = self.convert_mp4_to_mp3(media_path)
                if mp3_path:
                    audio_path = Path(mp3_path)
                    logging.info(f"Using converted MP3: {audio_path.name}")
                else:
                    # Fallback to regular extraction
                    audio_path = self.output_dirs["audio"] / f"{media_path.stem}.mp3"
                    if not self.extract_audio(media_path, audio_path):
                        return None
            else:
                # Regular extraction for smaller files
                audio_path = self.output_dirs["audio"] / f"{media_path.stem}.mp3"
                if not self.extract_audio(media_path, audio_path):
                    return None
        elif media_path.suffix.lower() in {".mov", ".avi", ".mkv", ".m4v"}:
            audio_path = self.output_dirs["audio"] / f"{media_path.stem}.mp3"
            if not self.extract_audio(media_path, audio_path):
                return None
        elif media_path.suffix.lower() in {".mp3", ".m4a", ".wav", ".flac", ".aac"}:
            audio_path = media_path
        else:
            logging.error(f"Unsupported media format: {media_path.suffix}")
            return None

        # Step 2: Check if audio needs splitting (long duration)
        segments = [audio_path]  # Default: process as single file
        if (
            split_long_audio
            and duration_minutes
            and duration_minutes > self.max_duration_minutes
        ):
            logging.info(
                f"Long audio file ({duration_minutes:.1f} minutes), splitting into segments..."
            )
            segments = self.split_audio(
                audio_path, segment_length_seconds=self.max_duration_minutes * 60
            )
            if not segments:
                logging.warning("Split failed, processing as single file")
                segments = [audio_path]

        try:
            # Step 3: Process segments (single file or multiple if split)
            all_transcripts = []
            all_analyses = []

            for i, segment_path in enumerate(segments, 1):
                if len(segments) > 1:
                    logging.info(
                        f"Processing segment {i}/{len(segments)}: {segment_path.name}"
                    )

                # Transcribe segment
                transcript_data = self.transcriber.transcribe_audio(
                    segment_path, language=language
                )
                if not transcript_data:
                    logging.warning(f"Transcription failed for segment {i}")
                    continue

                transcript_text = self.transcriber.format_transcript(transcript_data)

                # Add segment marker if multiple segments
                if len(segments) > 1:
                    segment_marker = f"\n\n=== SEGMENT {i}/{len(segments)}: {segment_path.name} ===\n\n"
                    all_transcripts.append(segment_marker + transcript_text)
                else:
                    all_transcripts.append(transcript_text)

                # Analyze segment (for long files, analyze each segment)
                if len(segments) > 1:
                    segment_analysis = self.analyzer.analyze_content(
                        transcript_text,
                        f"{media_path.name} (Segment {i}/{len(segments)})",
                        "audio",
                    )
                    if segment_analysis:
                        all_analyses.append(
                            f"\n=== SEGMENT {i} ANALYSIS ===\n{segment_analysis}\n"
                        )

            if not all_transcripts:
                logging.error("No transcripts generated")
                return None

            # Combine all transcripts
            combined_transcript = "\n".join(all_transcripts)

            # Save transcript
            with open(transcript_path, "w", encoding="utf-8") as f:
                f.write(combined_transcript)
            logging.info(f"Transcript saved: {transcript_path}")

            # Step 4: Analyze (combined analysis for split files, or single for short files)
            media_type = (
                "video"
                if media_path.suffix.lower() in {".mp4", ".mov", ".avi", ".mkv", ".m4v"}
                else "audio"
            )

            if len(segments) > 1:
                # For split files, create combined analysis
                combined_analysis_text = self.analyzer.analyze_content(
                    combined_transcript, media_path.name, media_type
                )
                if combined_analysis_text:
                    # Combine segment analyses with overall analysis
                    analysis_text = f"""OVERALL ANALYSIS:
{combined_analysis_text}

{'='*80}

SEGMENT-BY-SEGMENT ANALYSIS:
{''.join(all_analyses)}
"""
                else:
                    analysis_text = (
                        f"SEGMENT-BY-SEGMENT ANALYSIS:\n{''.join(all_analyses)}"
                    )
            else:
                # Single file analysis
                analysis_text = self.analyzer.analyze_content(
                    combined_transcript, media_path.name, media_type
                )

            if not analysis_text:
                logging.warning(f"Analysis failed for: {media_path.name}")
                return {
                    "transcript": transcript_path,
                    "analysis": None,
                    "status": "transcript_only",
                }

            # Save analysis
            report = f"""MEDIA ANALYSIS REPORT
==============================
File: {media_path.name}
Processed: {datetime.now().strftime('%a %b %d %H:%M:%S %Y')}
API: OpenAI Whisper + GPT-4
Media Type: {media_type}
Duration: {duration_minutes:.1f} minutes (if available)
File Size: {file_size_mb:.1f} MB
Segments Processed: {len(segments)}

{analysis_text}
"""
            with open(analysis_path, "w", encoding="utf-8") as f:
                f.write(report)
            logging.info(f"Analysis saved: {analysis_path}")

            return {
                "transcript": transcript_path,
                "analysis": analysis_path,
                "status": "success",
                "segments": len(segments),
            }

        finally:
            # Clean up temporary files
            # Don't delete converted MP3s (they're in mp3 directory, keep for reuse)
            if audio_path and audio_path != media_path:
                # Only delete if it's in audio_temp (temporary extraction)
                if str(audio_path.parent) == str(self.output_dirs["audio"]):
                    if audio_path.exists():
                        audio_path.unlink()
                        logging.debug(f"Cleaned up temporary: {audio_path}")

            # Clean up segment files if we split
            if len(segments) > 1 and segments[0].parent.name.endswith("_segments"):
                segments_dir = segments[0].parent
                try:
                    import shutil

                    shutil.rmtree(segments_dir)
                    logging.debug(f"Cleaned up segments directory: {segments_dir}")
                except:
                    pass


def main():
    parser = argparse.ArgumentParser(
        description="Best Transcription and Analysis Workflow",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Process a single video
  python3 best_transcript_analysis.py video.mp4
  
  # Process multiple files
  python3 best_transcript_analysis.py video1.mp4 video2.mp3
  
  # Process with specific language
  python3 best_transcript_analysis.py video.mp4 --language es
  
  # Force reprocess existing files
  python3 best_transcript_analysis.py video.mp4 --force
  
  # Process in parallel (faster)
  python3 best_transcript_analysis.py *.mp4 --max-workers 3
        """,
    )
    parser.add_argument(
        "media_files", nargs="+", help="Media files to process (video or audio)"
    )
    parser.add_argument(
        "--force", action="store_true", help="Reprocess already analyzed files"
    )
    parser.add_argument(
        "--max-workers",
        type=int,
        default=3,
        help="Max concurrent processes (default: 3)",
    )
    parser.add_argument(
        "--language", default="en", help="Language code for transcription (default: en)"
    )
    parser.add_argument(
        "--max-file-size-mb",
        type=float,
        default=100,
        help="Convert MP4 to MP3 if larger than this (default: 100 MB)",
    )
    parser.add_argument(
        "--max-duration-minutes",
        type=int,
        default=15,
        help="Split audio if longer than this (default: 15 minutes)",
    )
    parser.add_argument(
        "--no-convert-large",
        action="store_true",
        help="Don't convert large MP4s to MP3",
    )
    parser.add_argument(
        "--no-split-long", action="store_true", help="Don't split long audio files"
    )
    parser.add_argument(
        "--log-file",
        default="/Users/steven/Movies/logs/best_transcript_analysis.log",
        help="Log file path",
    )

    args = parser.parse_args()

    # Setup logging
    log_dir = Path(args.log_file).parent
    log_dir.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.FileHandler(args.log_file),
            logging.StreamHandler(sys.stdout),
        ],
    )

    # Initialize processor
    processor = BestMediaProcessor(
        max_file_size_mb=args.max_file_size_mb,
        max_duration_minutes=args.max_duration_minutes,
    )

    # Process media files
    logging.info(f"Starting processing of {len(args.media_files)} files")
    logging.info(
        f"Settings: max_file_size={args.max_file_size_mb}MB, max_duration={args.max_duration_minutes}min"
    )

    results = []
    with ThreadPoolExecutor(max_workers=args.max_workers) as executor:
        futures = {
            executor.submit(
                processor.process_media,
                media,
                args.force,
                args.language,
                convert_large_mp4=not args.no_convert_large,
                split_long_audio=not args.no_split_long,
            ): media
            for media in args.media_files
        }

        with tqdm(total=len(futures), desc="Processing media") as pbar:
            for future in as_completed(futures):
                media = futures[future]
                try:
                    result = future.result()
                    results.append((media, result))
                except Exception as e:
                    logging.error(f"Error processing {media}: {e}")
                    results.append((media, None))
                finally:
                    pbar.update(1)

    # Summary
    successful = sum(
        1 for _, result in results if result and result.get("status") == "success"
    )
    transcript_only = sum(
        1
        for _, result in results
        if result and result.get("status") == "transcript_only"
    )
    already_exists = sum(
        1
        for _, result in results
        if result and result.get("status") == "already_exists"
    )
    failed = sum(1 for _, result in results if not result)

    logging.info("=" * 70)
    logging.info("PROCESSING SUMMARY")
    logging.info("=" * 70)
    logging.info(f"✅ Successfully processed: {successful}")
    logging.info(f"📝 Transcript only (analysis failed): {transcript_only}")
    logging.info(f"⏭️  Already exists (skipped): {already_exists}")
    logging.info(f"❌ Failed: {failed}")
    logging.info(f"Total: {len(results)}")
    logging.info("=" * 70)


if __name__ == "__main__":
    main()
