
from sonar_sounds.library.store import LibraryStore


def test_add_and_read_track(tmp_path):
    audio = tmp_path / "test_song.mp3"
    audio.write_bytes(b"test audio")

    store = LibraryStore(tmp_path / "library.db")

    assert store.add_track(audio) is True

    tracks = store.get_tracks()

    assert len(tracks) == 1
    assert tracks[0]["title"] == "test_song"


def test_prevent_duplicate_tracks(tmp_path):
    audio = tmp_path / "song.mp3"
    audio.write_bytes(b"test audio")

    store = LibraryStore(tmp_path / "library.db")

    assert store.add_track(audio) is True
    assert store.add_track(audio) is False
    assert len(store.get_tracks()) == 1


def test_remove_missing_tracks(tmp_path):
    audio = tmp_path / "song.mp3"
    audio.write_bytes(b"test audio")

    store = LibraryStore(tmp_path / "library.db")
    store.add_track(audio)

    audio.unlink()

    assert store.remove_missing_tracks() == 1
    assert store.get_tracks() == []


def test_save_and_retrieve_track_metadata(tmp_path, monkeypatch):
    from sonar_sounds.library import store as store_module

    audio = tmp_path / "metadata_song.mp3"
    audio.write_bytes(b"test audio")

    monkeypatch.setattr(
        store_module,
        "read_metadata",
        lambda path: {
            "title": "Midnight Dreams",
            "artist": "Test Artist",
            "album": "First Album",
            "duration": 210.5,
        },
    )

    store = LibraryStore(tmp_path / "library.db")

    assert store.add_track(audio) is True

    tracks = store.get_tracks()

    assert len(tracks) == 1
    assert tracks[0]["title"] == "Midnight Dreams"
    assert tracks[0]["artist"] == "Test Artist"
    assert tracks[0]["album"] == "First Album"
    assert tracks[0]["duration"] == 210.5
