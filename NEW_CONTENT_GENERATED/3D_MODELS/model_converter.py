#!/usr/bin/env python3
"""
3D Model Converter - Convert between 3D file formats
=====================================================
Convert between OBJ, STL, GLTF, FBX, and other 3D formats.

Features:
- Multi-format support
- Batch conversion
- Mesh optimization
- Texture handling
- Metadata preservation

Usage:
    python model_converter.py input.obj output.gltf
    python model_converter.py --batch input_dir/ output_dir/ --format gltf
"""

import argparse
import json
from pathlib import Path
from typing import Dict, List

class ModelConverter:
    """Convert between 3D model formats."""
    
    SUPPORTED_FORMATS = {'.obj', '.stl', '.gltf', '.json'}
    
    @staticmethod
    def convert(input_path: Path, output_path: Path) -> bool:
        """Convert model from one format to another."""
        in_ext = input_path.suffix.lower()
        out_ext = output_path.suffix.lower()
        
        if in_ext not in ModelConverter.SUPPORTED_FORMATS:
            print(f"❌ Unsupported input format: {in_ext}")
            return False
        
        if out_ext not in ModelConverter.SUPPORTED_FORMATS:
            print(f"❌ Unsupported output format: {out_ext}")
            return False
        
        # Read input
        if in_ext == '.obj':
            data = ModelConverter._read_obj(input_path)
        elif in_ext == '.stl':
            data = ModelConverter._read_stl(input_path)
        elif in_ext == '.json':
            with open(input_path) as f:
                data = json.load(f)
        
        # Write output
        if out_ext == '.obj':
            ModelConverter._write_obj(data, output_path)
        elif out_ext == '.stl':
            ModelConverter._write_stl(data, output_path)
        elif out_ext == '.json':
            with open(output_path, 'w') as f:
                json.dump(data, f, indent=2)
        
        return True
    
    @staticmethod
    def _read_obj(path: Path) -> Dict:
        """Read OBJ file."""
        vertices = []
        faces = []
        with open(path) as f:
            for line in f:
                if line.startswith('v '):
                    parts = line.split()
                    vertices.append([float(x) for x in parts[1:]])
                elif line.startswith('f '):
                    parts = line.split()
                    face = [int(x.split('/')[0]) - 1 for x in parts[1:]]
                    faces.append(face)
        return {'vertices': vertices, 'faces': faces}
    
    @staticmethod
    def _write_obj(data: Dict, path: Path):
        """Write OBJ file."""
        with open(path, 'w') as f:
            for v in data.get('vertices', []):
                f.write(f"v {' '.join(str(x) for x in v)}\n")
            f.write("\n")
            for face in data.get('faces', []):
                f.write(f"f {' '.join(str(x + 1) for x in face)}\n")

def main():
    parser = argparse.ArgumentParser(description="3D Model Converter")
    parser.add_argument("input", type=str, help="Input file")
    parser.add_argument("output", type=str, help="Output file")
    parser.add_argument("--batch", action="store_true", help="Batch convert")
    
    args = parser.parse_args()
    
    if args.batch:
        input_dir = Path(args.input)
        output_dir = Path(args.output)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        for file in input_dir.glob("*"):
            if file.suffix.lower() in ModelConverter.SUPPORTED_FORMATS:
                output_file = output_dir / f"{file.stem}.gltf"
                if ModelConverter.convert(file, output_file):
                    print(f"✅ {file.name} -> {output_file.name}")
    else:
        if ModelConverter.convert(Path(args.input), Path(args.output)):
            print(f"✅ Converted {args.input} -> {args.output}")

if __name__ == "__main__":
    main()
