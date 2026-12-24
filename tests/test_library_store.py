from pathlib import Path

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


def test_search_tracks_by_title_artist_and_album(tmp_path, monkeypatch):
    from sonar_sounds.library import store as store_module

    metadata_map = {
        "track1.mp3": {
            "title": "Neon Horizon",
            "artist": "Synthwave Kid",
            "album": "Night Drive",
            "duration": 180.0,
        },
        "track2.mp3": {
            "title": "Ocean Breeze",
            "artist": "Luna",
            "album": "Summer Waves",
            "duration": 200.0,
        },
        "track3.mp3": {
            "title": "Starlight",
            "artist": "Echoes",
            "album": "Midnight Echo",
            "duration": 240.0,
        },
    }

    for name in metadata_map:
        (tmp_path / name).write_bytes(b"test audio")
def test_search_tracks_by_title_artist_and_album(tmp_path, monkeypatch):
    from sonar_sounds.library import store as store_module

    audio_files = [
        tmp_path / "song1.mp3",
        tmp_path / "song2.mp3",
        tmp_path / "song3.mp3",
    ]

    metadata = {
        "song1.mp3": {
            "title": "Midnight Dreams",
            "artist": "Arijit Singh",
            "album": "Melody",
            "duration": 200,
        },
        "song2.mp3": {
            "title": "Sunrise",
            "artist": "The Weeknd",
            "album": "After Hours",
            "duration": 180,
        },
        "song3.mp3": {
            "title": "Starboy",
            "artist": "The Weeknd",
            "album": "Starboy Album",
            "duration": 190,
        },
    }

    for audio in audio_files:
        audio.write_bytes(b"test audio")

    monkeypatch.setattr(
        store_module,
        "read_metadata",
        lambda path: metadata_map[path.name],
    )

    store = LibraryStore(tmp_path / "library.db")
    for name in metadata_map:
        store.add_track(tmp_path / name)

    # Search by title (case-insensitive, partial)
    by_title = store.search_tracks("horizon")
    assert [t["title"] for t in by_title] == ["Neon Horizon"]

    # Search by artist
    by_artist = store.search_tracks("luna")
    assert [t["title"] for t in by_artist] == ["Ocean Breeze"]

    # Search by album
    by_album = store.search_tracks("midnight")
    assert [t["title"] for t in by_album] == ["Starlight"]

    # Empty or whitespace query returns all tracks
    assert len(store.search_tracks("")) == 3
    assert len(store.search_tracks("   ")) == 3

    # Non-matching query returns empty list
    assert store.search_tracks("nonexistent") == []
        lambda path: metadata[Path(path).name],
    )

    store = LibraryStore(tmp_path / "library.db")

    for audio in audio_files:
        store.add_track(audio)

    assert len(store.search_tracks("Midnight")) == 1
    assert len(store.search_tracks("Arijit")) == 1
    assert len(store.search_tracks("After Hours")) == 1
    assert len(store.search_tracks("weeknd")) == 2
    assert len(store.search_tracks("unknown")) == 0


def test_search_tracks_empty_query_returns_all(tmp_path):
    store = LibraryStore(tmp_path / "library.db")

    assert store.search_tracks("") == []
    assert store.search_tracks("   ") == []
