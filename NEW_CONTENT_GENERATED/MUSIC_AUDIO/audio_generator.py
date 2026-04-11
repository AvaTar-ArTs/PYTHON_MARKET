#!/usr/bin/env python3
"""
Audio Generator - Procedural Audio Generation and Processing
=============================================================
Generate tones, beats, melodies, and process audio files.

Features:
- Tone generation
- Beat creation
- WAV file output
- Audio effects
- Batch processing

Usage:
    python audio_generator.py --tone sine --freq 440 --duration 2 --output tone.wav
    python audio_generator.py --beat 120 --bars 4 --output beat.wav
"""

import argparse
import math
import struct
from pathlib import Path
from typing import List

class AudioGenerator:
    """Generate procedural audio."""
    
    SAMPLE_RATE = 44100
    
    @staticmethod
    def generate_tone(frequency: float = 440.0, duration: float = 1.0, wave_type: str = "sine") -> List[int]:
        """Generate audio tone."""
        samples = []
        num_samples = int(AudioGenerator.SAMPLE_RATE * duration)
        
        for i in range(num_samples):
            t = i / AudioGenerator.SAMPLE_RATE
            
            if wave_type == "sine":
                value = math.sin(2 * math.pi * frequency * t)
            elif wave_type == "square":
                value = 1.0 if math.sin(2 * math.pi * frequency * t) > 0 else -1.0
            elif wave_type == "sawtooth":
                value = 2 * (frequency * t - math.floor(0.5 + frequency * t))
            elif wave_type == "triangle":
                value = 2 * abs(2 * (frequency * t - math.floor(0.5 + frequency * t))) - 1
            else:
                value = 0
            
            samples.append(int(value * 32767))
        
        return samples
    
    @staticmethod
    def generate_beat(bpm: int = 120, bars: int = 4) -> List[int]:
        """Generate simple beat pattern."""
        samples = []
        beat_duration = 60.0 / bpm
        total_duration = beat_duration * 4 * bars
        
        for i in range(int(AudioGenerator.SAMPLE_RATE * total_duration)):
            t = i / AudioGenerator.SAMPLE_RATE
            beat_pos = (t % beat_duration) / beat_duration
            
            # Kick on beats 1, 5, 9, 13
            beat_num = int(t / beat_duration) % 4
            if beat_num == 0 and beat_pos < 0.1:
                value = math.exp(-beat_pos * 50) * math.sin(2 * math.pi * 60 * t)
            # Snare on beats 2, 4
            elif beat_num in [1, 3] and beat_pos < 0.1:
                value = math.exp(-beat_pos * 30) * 0.5
            else:
                value = 0
            
            samples.append(int(value * 32767))
        
        return samples
    
    @staticmethod
    def save_wav(samples: List[int], output_path: Path):
        """Save samples to WAV file."""
        with open(output_path, 'wb') as f:
            # WAV header
            num_channels = 1
            sample_width = 2
            frame_rate = AudioGenerator.SAMPLE_RATE
            num_frames = len(samples)
            
            f.write(b'RIFF')
            f.write(struct.pack('<I', 36 + num_frames * sample_width))
            f.write(b'WAVE')
            f.write(b'fmt ')
            f.write(struct.pack('<I', 16))
            f.write(struct.pack('<H', 1))
            f.write(struct.pack('<H', num_channels))
            f.write(struct.pack('<I', frame_rate))
            f.write(struct.pack('<I', frame_rate * num_channels * sample_width))
            f.write(struct.pack('<H', num_channels * sample_width))
            f.write(struct.pack('<H', sample_width * 8))
            f.write(b'data')
            f.write(struct.pack('<I', num_frames * sample_width))
            
            for sample in samples:
                f.write(struct.pack('<h', sample))

def main():
    parser = argparse.ArgumentParser(description="Audio Generator")
    parser.add_argument("--tone", choices=["sine", "square", "sawtooth", "triangle"])
    parser.add_argument("--freq", type=float, default=440.0)
    parser.add_argument("--duration", type=float, default=1.0)
    parser.add_argument("--beat", type=int, help="BPM for beat generation")
    parser.add_argument("--bars", type=int, default=4)
    parser.add_argument("--output", type=str, default="output.wav")
    
    args = parser.parse_args()
    
    generator = AudioGenerator()
    
    if args.tone:
        samples = generator.generate_tone(args.freq, args.duration, args.tone)
    elif args.beat:
        samples = generator.generate_beat(args.beat, args.bars)
    else:
        samples = generator.generate_tone()
    
    output_path = Path(args.output)
    generator.save_wav(samples, output_path)
    
    print(f"✅ Generated audio -> {output_path}")
    print(f"   Samples: {len(samples)}")
    print(f"   Duration: {len(samples) / AudioGenerator.SAMPLE_RATE:.2f}s")

if __name__ == "__main__":
    main()
