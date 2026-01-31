import pytest
from src.audio_processor import AudioProcessor

def test_find_mp3_files_ignores_other_formats(tmp_path):
    """Should only return .mp3 files, ignore .wav, .txt, etc."""
    # Create test files
    (tmp_path / "audio1.mp3").touch()
    (tmp_path / "audio2.wav").touch()
    (tmp_path / "readme.txt").touch()
    
    balancer = AudioProcessor(str(tmp_path))
    mp3_files = balancer.find_audio_files()
    
    assert len(mp3_files) == 1
    assert mp3_files[0].endswith(".mp3")

def test_volume_normalization_respects_bounds():
    """Normalized volume should stay within min/max range."""
    balancer = AudioProcessor(min_db=-20, max_db=-10)
    # Test implementation here
    pass