import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication

from sonar_sounds.library import store as store_module
from sonar_sounds.library.store import LibraryStore
from sonar_sounds.main import SonarSounds


def _get_app():
    app = QApplication.instance()
    if app is None:
        app = QApplication([])
    return app


def test_library_search_and_clear_restores_full_library(tmp_path, monkeypatch):
    _get_app()

    metadata_map = {
        "a.mp3": {
            "title": "Neon Horizon",
            "artist": "Synthwave Kid",
            "album": "Night Drive",
            "duration": 180.0,
        },
        "b.mp3": {
            "title": "Ocean Breeze",
            "artist": "Luna",
            "album": "Summer Waves",
            "duration": 200.0,
        },
    }

    for name in metadata_map:
        (tmp_path / name).write_bytes(b"test audio")

    monkeypatch.setattr(
        store_module,
        "read_metadata",
        lambda path: metadata_map[path.name],
    )

    test_store = LibraryStore(tmp_path / "library.db")
    for name in metadata_map:
        test_store.add_track(tmp_path / name)

    monkeypatch.setattr(
        "sonar_sounds.main.LibraryStore",
        lambda: test_store,
    )

    window = SonarSounds()
    try:
        assert window.library.rowCount() == 2
        assert window.track_count.text() == "2 TRACKS"
        assert window.empty_search_label.isHidden()

        # Filter by artist
        window.search_input.setText("luna")
        assert window.library.rowCount() == 1
        assert window.library.item(0, 0).text() == "Ocean Breeze"
        assert window.track_count.text() == "1 TRACKS"
        assert window.empty_search_label.isHidden()

        # No matching tracks shows empty-state message
        window.search_input.setText("zzzzzz")
        assert window.library.rowCount() == 0
        assert window.track_count.text() == "0 TRACKS"
        assert not window.empty_search_label.isHidden()
        assert window.empty_search_label.text() == "No matching tracks found."

        # Clicking Clear restores full library
        window.clear_button.click()
        assert window.search_input.text() == ""
        assert window.library.rowCount() == 2
        assert window.track_count.text() == "2 TRACKS"
        assert window.empty_search_label.isHidden()
    finally:
        window.close()
