import pydub
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('audio-balancer.log'),
        logging.StreamHandler()
    ]
)

AUDIO_FORMATS = [".mp3", ".wav", ".flac"]

class AudioProcessor:
    # parser = argparse.ArgumentParser(description='Balance audio files')
    # parser.add_argument('--input_directory', required=True, help='Directory containing MP3 files to be processed')
    # parser.add_argument('--min-volume', type=float, default=-20.0, help='Minimum volume in dB')
    # parser.add_argument('--max-volume', type=float, default=-3.0, help='Maximum volume in dB')


    def __init__(self, input_directory, min_db=-20, max_db=-10, output_directory=None):
        self.input_directory = input_directory
        self.min_db = min_db
        self.max_db = max_db
        self.output_directory = output_directory if output_directory else input_directory


    def find_audio_files(self):
        """Find all audio files in the specified directory, recursively."""
        files = []
        for ext in AUDIO_FORMATS:
            files.extend(Path(self.input_directory).glob(f"**/*{ext}"))
        return files


    def load_audio_file(self, file_path):
        """Load an audio file using pydub."""
        file_path = str(file_path)
        if file_path.endswith(".mp3"):
            return pydub.AudioSegment.from_mp3(file_path)
        elif file_path.endswith(".wav"):
            return pydub.AudioSegment.from_wav(file_path)
        elif file_path.endswith(".flac"):
            return pydub.AudioSegment.from_file(file_path, format="flac")
        else:
            raise ValueError(f"Unsupported audio format for file: {file_path}")


    def normalize_volume(self, input_file_path, output_file_path):
        """Normalize the volume of the given audio file within the specified bounds."""
        input_file_path = str(input_file_path)
        audio = self.load_audio_file(input_file_path)
        file_extension = Path(input_file_path).suffix.lower()[1:]  # Get extension without dot
        current_db = audio.dBFS
        
        if current_db < self.min_db:
            change_in_db = self.min_db - current_db
            normalized_audio = audio.apply_gain(change_in_db)
        elif current_db > self.max_db:
            change_in_db = self.max_db - current_db
            normalized_audio = audio.apply_gain(change_in_db)
        else:
            normalized_audio = audio  # Already within bounds
        
        normalized_audio.export(output_file_path, format=file_extension)


    def trim_silence(self, input_file_path, output_file_path, silence_thresh=-20.0, chunk_size=500):
        """Trim silence from the beginning and end of the audio file."""
        input_file_path = str(input_file_path)
        audio = self.load_audio_file(input_file_path)
        file_extension = Path(input_file_path).suffix.lower()[1:]  # Get extension without dot
        trimmed_audio = pydub.effects.strip_silence(audio, silence_len=chunk_size, silence_thresh=silence_thresh, padding=100)
        trimmed_audio.export(output_file_path, format=file_extension)
    
    
    def process_all_files(self):
        """Process all audio files in the directory to normalize their volume."""
        audio_files = self.find_audio_files()
        for input_file_path in audio_files:
            output_file_path = Path(self.output_directory) / input_file_path.name
            self.trim_silence(input_file_path, output_file_path)
            self.normalize_volume(input_file_path, output_file_path)