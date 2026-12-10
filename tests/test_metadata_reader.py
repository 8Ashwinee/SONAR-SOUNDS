
from types import SimpleNamespace

from sonar_sounds.metadata import reader


def test_read_metadata(tmp_path, monkeypatch):
    audio_file = tmp_path / "track.mp3"
    audio_file.write_bytes(b"test")

    fake_audio = SimpleNamespace(
        tags={
            "title": ["My Song"],
            "artist": ["My Artist"],
            "album": ["My Album"],
        },
        info=SimpleNamespace(length=185.5),
    )

    monkeypatch.setattr(
        reader, "File",
        lambda *args, **kwargs: fake_audio
    )

    metadata = reader.read_metadata(audio_file)

    assert metadata["title"] == "My Song"
    assert metadata["artist"] == "My Artist"
    assert metadata["album"] == "My Album"
    assert metadata["duration"] == 185.5


def test_metadata_fallback(tmp_path, monkeypatch):
    audio_file = tmp_path / "unknown_track.mp3"
    audio_file.write_bytes(b"test")

    monkeypatch.setattr(
        reader, "File",
        lambda *args, **kwargs: None
    )

    metadata = reader.read_metadata(audio_file)

    assert metadata["title"] == "unknown_track"
    assert metadata["artist"] == "Unknown Artist"
    assert metadata["album"] == "Unknown Album"
    assert metadata["duration"] == 0.0
