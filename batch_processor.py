#!/usr/bin/env python3
"""
Batch SRT Generator
Process multiple files at once to generate SRT subtitles
"""

import os
import sys
import argparse
from pathlib import Path
from srt_maker import SRTMaker

def find_media_files(directory, recursive=True):
    """
    Find all supported media files in a directory.
    
    Args:
        directory (str): Directory to search
        recursive (bool): Whether to search recursively
        
    Returns:
        list: List of media file paths
    """
    supported_extensions = [
        '.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv', '.webm',  # Video
        '.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a', '.wma'   # Audio
    ]
    
    media_files = []
    search_path = Path(directory)
    
    if recursive:
        for ext in supported_extensions:
            media_files.extend(search_path.rglob(f"*{ext}"))
    else:
        for ext in supported_extensions:
            media_files.extend(search_path.glob(f"*{ext}"))
    
    return [str(f) for f in media_files]

def main():
    parser = argparse.ArgumentParser(description="Batch convert video/audio files to SRT subtitles")
    parser.add_argument("--input-dir", "-i", required=True, 
                       help="Input directory containing media files")
    parser.add_argument("--output-dir", "-o", 
                       help="Output directory for SRT files (default: same as input)")
    parser.add_argument("--language", "-l", default="en", choices=["en", "sl"],
                       help="Language for transcription (en=English, sl=Slovene)")
    parser.add_argument("--model", "-m", default="large-v3",
                       choices=["tiny", "base", "small", "medium", "large", "large-v2", "large-v3"],
                       help="Whisper model size")
    parser.add_argument("--recursive", "-r", action="store_true",
                       help="Search for files recursively in subdirectories")
    parser.add_argument("--filter", "-f",
                       help="Filter files by pattern (e.g., '*.mp4' or 'video*')")
    
    args = parser.parse_args()
    
    # Validate input directory
    if not os.path.exists(args.input_dir):
        print(f"Error: Input directory does not exist: {args.input_dir}")
        return 1
    
    # Set output directory
    output_dir = args.output_dir if args.output_dir else args.input_dir
    os.makedirs(output_dir, exist_ok=True)
    
    # Find media files
    print(f"Searching for media files in: {args.input_dir}")
    media_files = find_media_files(args.input_dir, args.recursive)
    
    # Apply filter if specified
    if args.filter:
        import fnmatch
        media_files = [f for f in media_files if fnmatch.fnmatch(Path(f).name, args.filter)]
    
    if not media_files:
        print("No supported media files found!")
        return 1
    
    print(f"Found {len(media_files)} media files:")
    for i, file in enumerate(media_files, 1):
        print(f"  {i}. {Path(file).name}")
    print()
    
    # Confirm processing
    response = input(f"Process {len(media_files)} files with language '{args.language}' and model '{args.model}'? (y/N): ")
    if response.lower() not in ['y', 'yes']:
        print("Cancelled.")
        return 0
    
    # Initialize SRT maker
    print(f"Initializing Whisper model: {args.model}")
    srt_maker = SRTMaker(model_size=args.model)
    
    # Process files
    successful = 0
    failed = 0
    
    for i, input_file in enumerate(media_files, 1):
        try:
            print(f"\n[{i}/{len(media_files)}] Processing: {Path(input_file).name}")
            
            # Generate output filename
            output_file = Path(output_dir) / f"{Path(input_file).stem}_{args.language}.srt"
            
            # Check if output already exists
            if output_file.exists():
                response = input(f"Output file exists: {output_file.name}. Overwrite? (y/N): ")
                if response.lower() not in ['y', 'yes']:
                    print("Skipped.")
                    continue
            
            # Process the file
            result = srt_maker.process_file(input_file, args.language, str(output_file))
            print(f"✓ Success: {Path(result).name}")
            successful += 1
            
        except Exception as e:
            print(f"✗ Error processing {Path(input_file).name}: {str(e)}")
            failed += 1
            continue
    
    # Summary
    print(f"\n{'='*50}")
    print(f"BATCH PROCESSING COMPLETE")
    print(f"{'='*50}")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print(f"Total: {len(media_files)}")
    
    if successful > 0:
        print(f"\nSRT files saved to: {output_dir}")
    
    return 0 if failed == 0 else 1

if __name__ == "__main__":
    exit(main())
