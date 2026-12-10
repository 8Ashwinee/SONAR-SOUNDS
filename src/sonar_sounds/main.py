
import sys
from pathlib import Path

from PySide6.QtCore import Qt, QUrl
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLabel,
    QFileDialog,
    QSlider,
    QFrame,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
)
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput

from .library.store import LibraryStore


AUDIO_FORMATS = {
    ".mp3", ".wav", ".flac", ".m4a",
    ".aac", ".ogg", ".wma"
}


class SonarSounds(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("SONAR SOUNDS")
        self.resize(1100, 700)

        self.tracks = []
        self.current_index = -1

        self.library_store = LibraryStore()

        self.player = QMediaPlayer(self)
        self.audio = QAudioOutput(self)
        self.player.setAudioOutput(self.audio)
        self.audio.setVolume(0.7)

        self.build_ui()
        self.load_library()
        self.connect_player()

    def build_ui(self):
        root = QWidget()
        self.setCentralWidget(root)

        main = QHBoxLayout(root)
        main.setContentsMargins(0, 0, 0, 0)
        main.setSpacing(0)

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(225)

        side = QVBoxLayout(sidebar)
        side.setContentsMargins(22, 28, 18, 20)

        logo = QLabel("SONAR")
        logo.setObjectName("logo")

        subtitle = QLabel("S O U N D S")
        subtitle.setObjectName("subtitle")

        side.addWidget(logo)
        side.addWidget(subtitle)
        side.addSpacing(45)

        for name in ["HOME", "MY LIBRARY", "PLAYLISTS", "AUDIO TOOLS"]:
            button = QPushButton(name)
            button.setObjectName("navButton")
            side.addWidget(button)

        side.addStretch()

        version = QLabel("OPEN SOURCE. OPEN SOUND.")
        version.setObjectName("version")
        side.addWidget(version)

        main.addWidget(sidebar)

        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(35, 30, 35, 20)
        layout.setSpacing(18)

        header = QHBoxLayout()

        heading = QLabel("Your Music")
        heading.setObjectName("heading")

        import_button = QPushButton("+  Import Music Folder")
        import_button.setObjectName("importButton")
        import_button.clicked.connect(self.import_folder)

        header.addWidget(heading)
        header.addStretch()
        header.addWidget(import_button)

        layout.addLayout(header)

        description = QLabel(
            "Your music. Your tools. Your control."
        )
        description.setObjectName("description")
        layout.addWidget(description)

        self.track_count = QLabel("0 TRACKS")
        self.track_count.setObjectName("trackCount")
        layout.addWidget(self.track_count)

        # Music library table
        self.library = QTableWidget()
        self.library.setObjectName("library")
        self.library.setColumnCount(4)
        self.library.setHorizontalHeaderLabels(
            ["TITLE", "ARTIST", "ALBUM", "DURATION"]
        )

        self.library.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.library.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.library.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )

        self.library.verticalHeader().setVisible(False)
        self.library.horizontalHeader().setStretchLastSection(True)
        self.library.horizontalHeader().setSectionResizeMode(
            0, QHeaderView.ResizeMode.Stretch
        )

        self.library.setShowGrid(False)
        self.library.setAlternatingRowColors(False)

        self.library.cellDoubleClicked.connect(self.play_selected)

        layout.addWidget(self.library, 1)

        # Playback bar
        player_bar = QFrame()
        player_bar.setObjectName("playerBar")
        controls = QHBoxLayout(player_bar)

        self.track_label = QLabel("Nothing playing")
        self.track_label.setObjectName("trackLabel")
        self.track_label.setMinimumWidth(180)

        previous = QPushButton("|◀")
        play = QPushButton("▶")
        next_button = QPushButton("▶|")

        for button in (previous, play, next_button):
            button.setObjectName("controlButton")

        previous.clicked.connect(self.previous_track)
        play.clicked.connect(self.toggle_play)
        next_button.clicked.connect(self.next_track)

        self.position = QSlider(Qt.Orientation.Horizontal)
        self.position.setRange(0, 0)
        self.position.sliderMoved.connect(self.player.setPosition)

        controls.addWidget(self.track_label)
        controls.addWidget(previous)
        controls.addWidget(play)
        controls.addWidget(next_button)
        controls.addWidget(self.position, 1)

        layout.addWidget(player_bar)
        main.addWidget(content, 1)

        self.setStyleSheet("""
            QMainWindow, QWidget {
                background: #101116;
                color: #eeeeF5;
                font-family: Segoe UI;
                font-size: 13px;
            }

            #sidebar {
                background: #171820;
                border-right: 1px solid #292a35;
            }

            #logo {
                color: #a78bfa;
                font-size: 32px;
                font-weight: bold;
            }

            #subtitle {
                color: #9293a5;
                font-size: 11px;
            }

            #navButton {
                background: transparent;
                color: #b6b6c5;
                text-align: left;
                padding: 13px;
                border-radius: 7px;
            }

            #navButton:hover {
                background: #292638;
                color: white;
            }

            #version {
                color: #77788a;
                font-size: 9px;
            }

            #heading {
                font-size: 30px;
                font-weight: bold;
            }

            #description {
                color: #9b9cac;
                font-size: 14px;
            }

            #importButton {
                background: #8b5cf6;
                color: white;
                padding: 12px 18px;
                border-radius: 8px;
                font-weight: bold;
            }

            #importButton:hover {
                background: #a78bfa;
            }

            #trackCount {
                color: #9293a5;
                font-size: 11px;
                font-weight: bold;
            }

            #library {
                background: #171820;
                border: 1px solid #292a35;
                border-radius: 10px;
                padding: 8px;
                selection-background-color: #39304f;
            }

            #library::item {
                padding: 12px;
                border-radius: 6px;
            }

            #library::item:selected {
                background: #39304f;
            }

            QHeaderView::section {
                background: #171820;
                color: #9293a5;
                border: none;
                border-bottom: 1px solid #30313d;
                padding: 12px;
                font-weight: bold;
            }

            #playerBar {
                background: #1b1c26;
                border: 1px solid #30313d;
                border-radius: 10px;
                padding: 8px;
            }

            #trackLabel {
                color: #d7d5e5;
            }

            #controlButton {
                background: #302a40;
                color: white;
                border-radius: 18px;
                min-width: 38px;
                min-height: 36px;
            }

            #controlButton:hover {
                background: #8b5cf6;
            }

            QSlider::groove:horizontal {
                background: #393947;
                height: 5px;
                border-radius: 2px;
            }

            QSlider::handle:horizontal {
                background: #a78bfa;
                width: 12px;
                margin: -5px 0;
                border-radius: 6px;
            }
        """)

    def load_library(self):
        """Restore saved tracks and display their metadata."""

        self.library_store.remove_missing_tracks()
        saved_tracks = self.library_store.get_tracks()

        self.tracks = [
            Path(track["path"])
            for track in saved_tracks
        ]

        self.library.setRowCount(len(saved_tracks))

        for row, track in enumerate(saved_tracks):
            duration = float(track["duration"])
            minutes = int(duration // 60)
            seconds = int(duration % 60)

            values = [
                track["title"],
                track["artist"],
                track["album"],
                f"{minutes}:{seconds:02d}",
            ]

            for column, value in enumerate(values):
                item = QTableWidgetItem(str(value))
                item.setTextAlignment(
                    Qt.AlignmentFlag.AlignVCenter
                    | Qt.AlignmentFlag.AlignLeft
                )
                self.library.setItem(row, column, item)

        self.track_count.setText(
            f"{len(self.tracks)} TRACKS"
        )

    def import_folder(self):
        """Import supported audio files into the library."""

        folder = QFileDialog.getExistingDirectory(
            self, "Choose Your Music Folder"
        )

        if not folder:
            return

        added = 0

        for path in Path(folder).rglob("*"):
            if not path.is_file():
                continue

            if path.suffix.lower() not in AUDIO_FORMATS:
                continue

            try:
                if self.library_store.add_track(path):
                    added += 1

            except OSError as error:
                self.statusBar().showMessage(
                    f"Could not import {path.name}: {error}"
                )

        self.load_library()

        if added == 0:
            self.statusBar().showMessage(
                "No new supported audio files found."
            )
        else:
            self.statusBar().showMessage(
                f"Imported {added} new tracks."
            )

    def connect_player(self):
        self.player.durationChanged.connect(
            self.position.setMaximum
        )

        self.player.positionChanged.connect(
            self.position.setValue
        )

    def play_selected(self, row=None, column=None):
        """Play the track selected in the library table."""

        index = (
            self.library.currentRow()
            if row is None
            else row
        )

        if index >= 0:
            self.play_track(index)

    def play_track(self, index):
        if not 0 <= index < len(self.tracks):
            return

        self.current_index = index
        track = self.tracks[index]

        self.player.setSource(
            QUrl.fromLocalFile(str(track))
        )
        self.player.play()

        title_item = self.library.item(index, 0)
        artist_item = self.library.item(index, 1)

        title = title_item.text() if title_item else track.stem
        artist = artist_item.text() if artist_item else "Unknown Artist"

        self.track_label.setText(
            f"{title} — {artist}"
        )

        self.library.selectRow(index)

    def toggle_play(self):
        if (
            self.player.playbackState()
            == QMediaPlayer.PlaybackState.PlayingState
        ):
            self.player.pause()

        elif self.current_index >= 0:
            self.player.play()

        elif self.tracks:
            self.play_track(0)

    def next_track(self):
        if self.tracks:
            self.play_track(
                (self.current_index + 1) % len(self.tracks)
            )

    def previous_track(self):
        if self.tracks:
            index = max(0, self.current_index - 1)
            self.play_track(index)


def main():
    app = QApplication(sys.argv)

    window = SonarSounds()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
