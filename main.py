from src.audio_processor import AudioProcessor
from pathlib import Path

def main():
    input_directory = Path("./data") / "original"
    output_directory = Path("./data") / "processed"
    balancer = AudioProcessor(input_directory, output_directory)
    balancer.process_all_files()

if __name__ == "__main__":
    main()