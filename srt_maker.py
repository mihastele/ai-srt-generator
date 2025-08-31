import whisper
import os
import argparse
import ffmpeg
from pathlib import Path
from datetime import timedelta
import re

class SRTMaker:
    def __init__(self, model_size="large-v3"):
        """
        Initialize the SRT Maker with specified Whisper model.
        
        Args:
            model_size (str): Whisper model size. Options: tiny, base, small, medium, large, large-v2, large-v3
                             large-v3 is the most precise but requires more resources
        """
        self.model_size = model_size
        self.model = None
        self.supported_languages = {
            'en': 'English',
            'sl': 'Slovene'
        }
        self.supported_formats = {
            'video': ['.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv', '.webm'],
            'audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a', '.wma']
        }
    
    def load_model(self):
        """Load the Whisper model."""
        if self.model is None:
            print(f"Loading Whisper model: {self.model_size}")
            self.model = whisper.load_model(self.model_size)
            print("Model loaded successfully!")
    
    def is_supported_format(self, file_path):
        """Check if the file format is supported."""
        file_ext = Path(file_path).suffix.lower()
        all_formats = self.supported_formats['video'] + self.supported_formats['audio']
        return file_ext in all_formats
    
    def extract_audio(self, input_file, temp_audio_file="temp_audio.wav"):
        """
        Extract audio from video file or convert audio to WAV format.
        
        Args:
            input_file (str): Path to input file
            temp_audio_file (str): Path for temporary audio file
            
        Returns:
            str: Path to extracted/converted audio file
        """
        try:
            print(f"Extracting audio from: {input_file}")
            
            # Use ffmpeg to extract/convert audio
            (
                ffmpeg
                .input(input_file)
                .output(temp_audio_file, acodec='pcm_s16le', ac=1, ar='16000')
                .overwrite_output()
                .run(quiet=True)
            )
            
            print("Audio extraction completed!")
            return temp_audio_file
            
        except Exception as e:
            raise Exception(f"Error extracting audio: {str(e)}")
    
    def format_timestamp(self, seconds):
        """
        Convert seconds to SRT timestamp format (HH:MM:SS,mmm).
        
        Args:
            seconds (float): Time in seconds
            
        Returns:
            str: Formatted timestamp
        """
        td = timedelta(seconds=seconds)
        hours, remainder = divmod(td.total_seconds(), 3600)
        minutes, seconds = divmod(remainder, 60)
        milliseconds = int((seconds % 1) * 1000)
        
        return f"{int(hours):02d}:{int(minutes):02d}:{int(seconds):02d},{milliseconds:03d}"
    
    def transcribe_to_srt(self, audio_file, language, output_file):
        """
        Transcribe audio file and generate SRT subtitles.
        
        Args:
            audio_file (str): Path to audio file
            language (str): Language code (en, sl, etc.)
            output_file (str): Path for output SRT file
            
        Returns:
            str: Path to generated SRT file
        """
        if not self.model:
            self.load_model()
        
        if language not in self.supported_languages:
            raise ValueError(f"Language '{language}' not supported. Supported languages: {list(self.supported_languages.keys())}")
        
        print(f"Transcribing audio in {self.supported_languages[language]}...")
        
        # Transcribe with specified language and additional options for precision
        result = self.model.transcribe(
            audio_file,
            language=language,
            task="transcribe",
            verbose=True,
            word_timestamps=True,  # Enable word-level timestamps for better precision
            temperature=0.0,      # Use deterministic decoding for consistency
            beam_size=5,          # Use beam search for better quality
            best_of=5,           # Generate multiple candidates and pick the best
            patience=1.0          # Patience parameter for beam search
        )
        
        # Generate SRT content
        srt_content = []
        subtitle_index = 1
        
        for segment in result['segments']:
            start_time = self.format_timestamp(segment['start'])
            end_time = self.format_timestamp(segment['end'])
            text = segment['text'].strip()
            
            # Clean up the text
            text = re.sub(r'\s+', ' ', text)  # Replace multiple spaces with single space
            
            if text:  # Only add non-empty segments
                srt_content.append(f"{subtitle_index}")
                srt_content.append(f"{start_time} --> {end_time}")
                srt_content.append(text)
                srt_content.append("")  # Empty line between subtitles
                subtitle_index += 1
        
        # Write SRT file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(srt_content))
        
        print(f"SRT file generated: {output_file}")
        return output_file
    
    def process_file(self, input_file, language="en", output_file=None):
        """
        Process a single file to generate SRT subtitles.
        
        Args:
            input_file (str): Path to input video/audio file
            language (str): Language code for transcription
            output_file (str): Path for output SRT file (optional)
            
        Returns:
            str: Path to generated SRT file
        """
        if not os.path.exists(input_file):
            raise FileNotFoundError(f"Input file not found: {input_file}")
        
        if not self.is_supported_format(input_file):
            raise ValueError(f"Unsupported file format: {Path(input_file).suffix}")
        
        # Generate output filename if not provided
        if not output_file:
            input_path = Path(input_file)
            output_file = input_path.parent / f"{input_path.stem}_{language}.srt"
        
        temp_audio = None
        try:
            # Extract audio (this works for both video and audio files)
            temp_audio = self.extract_audio(input_file)
            
            # Transcribe and generate SRT
            result_file = self.transcribe_to_srt(temp_audio, language, output_file)
            
            print(f"Processing completed successfully!")
            print(f"Generated: {result_file}")
            
            return result_file
            
        finally:
            # Clean up temporary audio file
            if temp_audio and os.path.exists(temp_audio):
                try:
                    os.remove(temp_audio)
                except:
                    pass
    
    def process_batch(self, input_files, language="en", output_dir=None):
        """
        Process multiple files in batch.
        
        Args:
            input_files (list): List of input file paths
            language (str): Language code for transcription
            output_dir (str): Directory for output files (optional)
            
        Returns:
            list: List of generated SRT file paths
        """
        results = []
        
        for input_file in input_files:
            try:
                if output_dir:
                    output_file = Path(output_dir) / f"{Path(input_file).stem}_{language}.srt"
                else:
                    output_file = None
                
                result = self.process_file(input_file, language, output_file)
                results.append(result)
                
            except Exception as e:
                print(f"Error processing {input_file}: {str(e)}")
                continue
        
        return results

def main():
    parser = argparse.ArgumentParser(description="Convert video/audio files to SRT subtitles using OpenAI Whisper")
    parser.add_argument("--input", "-i", required=True, help="Input video/audio file path")
    parser.add_argument("--language", "-l", default="en", choices=["en", "sl"], 
                       help="Language for transcription (en=English, sl=Slovene)")
    parser.add_argument("--output", "-o", help="Output SRT file path (optional)")
    parser.add_argument("--model", "-m", default="large-v3", 
                       choices=["tiny", "base", "small", "medium", "large", "large-v2", "large-v3"],
                       help="Whisper model size (large-v3 is most precise)")
    
    args = parser.parse_args()
    
    try:
        # Create SRT maker instance
        srt_maker = SRTMaker(model_size=args.model)
        
        # Process the file
        result = srt_maker.process_file(args.input, args.language, args.output)
        
        print(f"\nSuccess! SRT file created: {result}")
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
