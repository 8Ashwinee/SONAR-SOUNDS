#---------------------------------------------------------------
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
    QStackedWidget,
    QListWidget,
    QListWidgetItem,
    QGridLayout,
    QLineEdit,
)

from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput

from .library.store import LibraryStore
from .ui.theme import APP_STYLE


AUDIO_FORMATS = {
    ".mp3", ".wav", ".flac", ".m4a",
    ".aac", ".ogg", ".wma",
}


class SonarSounds(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("SONAR SOUNDS")
        self.resize(1200, 760)
        self.setMinimumSize(950, 600)

        # All tracks remain in their original library order.
        self.tracks = []
        self.visible_tracks = []
        self.current_index = -1
        self.nav_buttons = {}

        self.library_store = LibraryStore()

        self.player = QMediaPlayer(self)
        self.audio = QAudioOutput(self)

        self.player.setAudioOutput(self.audio)
        self.audio.setVolume(0.7)

        self.build_ui()
        self.load_library()
        self.connect_player()

    # --------------------------------------------------
    # MAIN INTERFACE
    # --------------------------------------------------

    def build_ui(self):

        root = QWidget()
        self.setCentralWidget(root)

        main = QHBoxLayout(root)
        main.setContentsMargins(0, 0, 0, 0)
        main.setSpacing(0)

        # SIDEBAR

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(225)

        side = QVBoxLayout(sidebar)
        side.setContentsMargins(22, 28, 18, 20)
        side.setSpacing(10)

        logo = QLabel("SONAR")
        logo.setObjectName("logo")

        subtitle = QLabel("S O U N D S")
        subtitle.setObjectName("subtitle")

        side.addWidget(logo)
        side.addWidget(subtitle)
        side.addSpacing(40)

        section = QLabel("WORKSPACE")
        section.setObjectName("sectionLabel")
        side.addWidget(section)

        navigation = [
            ("HOME", 0),
            ("MY LIBRARY", 1),
            ("PLAYLISTS", 2),
            ("AUDIO TOOLS", 3),
        ]

        for name, index in navigation:
            button = QPushButton(name)
            button.setObjectName("navButton")
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.setCheckable(True)
            button.clicked.connect(
                lambda checked=False, page=index:
                self.change_workspace(page)
            )

            self.nav_buttons[index] = button
            side.addWidget(button)

        side.addStretch()

        version = QLabel("OPEN SOURCE. OPEN SOUND.")
        version.setObjectName("version")
        side.addWidget(version)

        main.addWidget(sidebar)

        # WORKSPACE AREA

        workspace = QWidget()
        workspace_layout = QVBoxLayout(workspace)
        workspace_layout.setContentsMargins(32, 28, 32, 18)
        workspace_layout.setSpacing(16)

        self.pages = QStackedWidget()

        self.pages.addWidget(self.create_home_page())
        self.pages.addWidget(self.create_library_page())
        self.pages.addWidget(self.create_playlists_page())
        self.pages.addWidget(self.create_tools_page())

        workspace_layout.addWidget(self.pages, 1)

        # PERSISTENT PLAYER

        workspace_layout.addWidget(self.create_player_bar())

        main.addWidget(workspace, 1)

        # THEME

        self.setStyleSheet(
            APP_STYLE + """
            QLabel#sectionLabel {
                color: #737F91;
                font-size: 10px;
                font-weight: bold;
                letter-spacing: 2px;
            }

            QLabel#pageTitle {
                font-size: 27px;
                font-weight: bold;
                color: #E8EAF0;
            }

            QLabel#pageDescription {
                color: #929CAB;
                font-size: 12px;
            }

            QFrame#dashboardCard {
                background: #1A1E26;
                border: 1px solid #292F3B;
                border-radius: 10px;
            }

            QLabel#cardTitle {
                color: #AAB4C3;
                font-size: 12px;
            }

            QLabel#cardValue {
                color: #E8EAF0;
                font-size: 27px;
                font-weight: bold;
            }

            QPushButton#secondaryButton {
                background: #202A38;
                border: 1px solid #34465D;
                color: #70B5FF;
                padding: 11px 16px;
                border-radius: 6px;
                font-weight: bold;
            }

            QPushButton#secondaryButton:hover {
                background: #293B51;
            }

            QPushButton#navButton:checked {
                background: #203C5C;
                color: #70B5FF;
                border-left: 3px solid #2685E8;
            }

            QListWidget#recentList {
                background: transparent;
                border: none;
                color: #DDE3EC;
                outline: none;
            }

            QListWidget#recentList::item {
                padding: 11px;
                border-bottom: 1px solid #292F3B;
            }

            QListWidget#recentList::item:selected {
                background: #203C5C;
            }
            """
        )

        self.change_workspace(0)

    # --------------------------------------------------
    # REUSABLE UI COMPONENTS
    # --------------------------------------------------

    def create_page_header(self, title, description):

        layout = QVBoxLayout()
        layout.setSpacing(7)

        heading = QLabel(title)
        heading.setObjectName("pageTitle")

        subtitle = QLabel(description)
        subtitle.setObjectName("pageDescription")

        layout.addWidget(heading)
        layout.addWidget(subtitle)

        return layout

    def create_stat_card(self, title):

        card = QFrame()
        card.setObjectName("dashboardCard")

        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 17, 20, 17)
        layout.setSpacing(10)

        heading = QLabel(title)
        heading.setObjectName("cardTitle")

        value = QLabel("0")
        value.setObjectName("cardValue")

        layout.addWidget(heading)
        layout.addWidget(value)
        layout.addStretch()

        return card, value

    # --------------------------------------------------
    # HOME DASHBOARD
    # --------------------------------------------------

    def create_home_page(self):

        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(22)

        layout.addLayout(
            self.create_page_header(
                "Welcome to SONAR.",
                "Your music. Your tools. Your control.",
            )
        )

        # QUICK ACTIONS

        actions = QHBoxLayout()

        import_button = QPushButton("+  Import Music")
        import_button.setObjectName("importButton")
        import_button.clicked.connect(self.import_folder)

        library_button = QPushButton("Open Library")
        library_button.setObjectName("secondaryButton")
        library_button.clicked.connect(
            lambda: self.change_workspace(1)
        )

        actions.addWidget(import_button)
        actions.addWidget(library_button)
        actions.addStretch()

        layout.addLayout(actions)

        # STATISTICS

        stats = QGridLayout()
        stats.setSpacing(14)

        track_card, self.home_track_count = (
            self.create_stat_card("TOTAL TRACKS")
        )

        playlist_card, self.home_playlist_count = (
            self.create_stat_card("PLAYLISTS")
        )

        stats.addWidget(track_card, 0, 0)
        stats.addWidget(playlist_card, 0, 1)

        layout.addLayout(stats)

        # RECENT MUSIC

        recent_heading = QLabel("Recently added")
        recent_heading.setObjectName("heading")

        layout.addWidget(recent_heading)

        self.recent_list = QListWidget()
        self.recent_list.setObjectName("recentList")

        self.recent_list.itemDoubleClicked.connect(
            self.play_recent_track
        )

        layout.addWidget(self.recent_list, 1)

        return page

    # --------------------------------------------------
    # MUSIC LIBRARY
    # --------------------------------------------------

    def create_library_page(self):

        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(16)

        header = QHBoxLayout()

        header.addLayout(
            self.create_page_header(
                "My Library",
                "Your personal music collection.",
            ),
            1,
        )

        import_button = QPushButton("+  Import Music Folder")
        import_button.setObjectName("importButton")
        import_button.clicked.connect(self.import_folder)

        header.addWidget(import_button)

        self.clear_button = QPushButton("Clear")
        header.addWidget(self.clear_button)

        layout.addLayout(header)

        self.track_count = QLabel("0 TRACKS")
        self.track_count.setObjectName("trackCount")
        layout.addWidget(self.track_count)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Search by title, artist, or album..."
        )
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(self.filter_tracks)

        # Connect the explicit Clear button after creating the input.
        self.clear_button.clicked.connect(self.search_input.clear)

        layout.addWidget(self.search_input)

        self.empty_search_label = QLabel(
            "No matching tracks found."
        )
        self.empty_search_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )
        self.empty_search_label.setVisible(False)

        layout.addWidget(self.empty_search_label)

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

        self.library.horizontalHeader().setStretchLastSection(
            True
        )

        self.library.horizontalHeader().setSectionResizeMode(
            0,
            QHeaderView.ResizeMode.Stretch,
        )

        self.library.setShowGrid(False)
        self.library.setAlternatingRowColors(False)

        self.library.cellDoubleClicked.connect(
            self.play_selected
        )

        layout.addWidget(self.library, 1)

        return page

    # --------------------------------------------------
    # PLAYLISTS WORKSPACE
    # --------------------------------------------------

    def create_playlists_page(self):

        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(18)

        layout.addLayout(
            self.create_page_header(
                "Playlists",
                "Organise your music into collections.",
            )
        )

        card = QFrame()
        card.setObjectName("dashboardCard")

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(24, 24, 24, 24)
        card_layout.setSpacing(12)

        title = QLabel("Playlist management")
        title.setObjectName("heading")

        description = QLabel(
            "Playlist creation and editing will be "
            "implemented in the next development milestone."
        )
        description.setObjectName("pageDescription")
        description.setWordWrap(True)

        card_layout.addWidget(title)
        card_layout.addWidget(description)

        layout.addWidget(card)
        layout.addStretch()

        return page

    # --------------------------------------------------
    # AUDIO TOOLS WORKSPACE
    # --------------------------------------------------

    def create_tools_page(self):

        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(18)

        layout.addLayout(
            self.create_page_header(
                "Audio Tools",
                "A creative workspace for working with sound.",
            )
        )

        tools = [
            (
                "Audio Editor",
                "Edit and arrange audio recordings.",
            ),
            (
                "Synthesizer",
                "Create sounds with synthesis instruments.",
            ),
            (
                "MIDI Studio",
                "Compose and arrange MIDI performances.",
            ),
        ]

        for name, description in tools:

            card = QFrame()
            card.setObjectName("dashboardCard")

            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(22, 18, 22, 18)

            title = QLabel(name)
            title.setObjectName("heading")

            detail = QLabel(description)
            detail.setObjectName("pageDescription")

            card_layout.addWidget(title)
            card_layout.addWidget(detail)

            layout.addWidget(card)

        layout.addStretch()

        return page

    # --------------------------------------------------
    # PLAYER BAR
    # --------------------------------------------------

    def create_player_bar(self):

        player_bar = QFrame()
        player_bar.setObjectName("playerBar")

        controls = QHBoxLayout(player_bar)
        controls.setContentsMargins(16, 12, 16, 12)
        controls.setSpacing(12)

        self.track_label = QLabel("Nothing playing")
        self.track_label.setObjectName("trackLabel")
        self.track_label.setMinimumWidth(180)

        previous = QPushButton("Prev")
        play = QPushButton("Play")
        next_button = QPushButton("Next")

        for button in (previous, play, next_button):
            button.setObjectName("controlButton")
            button.setCursor(
                Qt.CursorShape.PointingHandCursor
            )

        previous.clicked.connect(self.previous_track)
        play.clicked.connect(self.toggle_play)
        next_button.clicked.connect(self.next_track)

        self.position = QSlider(Qt.Orientation.Horizontal)
        self.position.setRange(0, 0)

        self.position.sliderMoved.connect(
            self.player.setPosition
        )

        controls.addWidget(self.track_label)
        controls.addWidget(previous)
        controls.addWidget(play)
        controls.addWidget(next_button)
        controls.addWidget(self.position, 1)

        return player_bar

    # --------------------------------------------------
    # NAVIGATION
    # --------------------------------------------------

    def change_workspace(self, index):

        if not 0 <= index < self.pages.count():
            return

        self.pages.setCurrentIndex(index)

        for page_index, button in self.nav_buttons.items():
            button.setChecked(page_index == index)

    # --------------------------------------------------
    # LIBRARY MANAGEMENT
    # --------------------------------------------------

    def load_library(self):

        self.library_store.remove_missing_tracks()

        all_tracks = self.library_store.get_tracks()

        # Keep the complete library in its original order.
        self.tracks = [
            Path(track["path"])
            for track in all_tracks
        ]

        self.home_track_count.setText(
            str(len(all_tracks))
        )

        self.recent_list.clear()

        # Display the five most recently added tracks.
        recent_tracks = sorted(
            all_tracks,
            key=lambda track: track.get("date_added") or "",
            reverse=True,
        )[:5]

        for track in recent_tracks:
            item = QListWidgetItem(
                f'{track["title"]}  —  {track["artist"]}'
            )

            item.setData(
                Qt.ItemDataRole.UserRole,
                track["path"],
            )

            self.recent_list.addItem(item)

        self.filter_tracks(self.search_input.text())

    def filter_tracks(self, query=""):
        """Filter the visible library without changing playback order."""

        results = self.library_store.search_tracks(query or "")

        self.visible_tracks = results

        self.library.setSortingEnabled(False)
        self.library.setRowCount(len(results))

        for row, track in enumerate(results):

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

                # Store the actual file path on the title cell.
                # This data moves with the row when sorting.
                if column == 0:
                    item.setData(
                        Qt.ItemDataRole.UserRole,
                        track["path"],
                    )

                self.library.setItem(row, column, item)

        # Enable sorting only after the table has been populated.
        self.library.setSortingEnabled(True)

        self.track_count.setText(
            f"{len(results)} TRACKS"
        )

        no_results = len(results) == 0

        self.library.setVisible(not no_results)
        self.empty_search_label.setVisible(no_results)

        if no_results:
            if (query or "").strip():
                self.empty_search_label.setText(
                    "No matching tracks found."
                )
            else:
                self.empty_search_label.setText(
                    "Your library is empty. Import some music to get started."
                )

    def import_folder(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Choose Your Music Folder",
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

    # --------------------------------------------------
    # PLAYBACK
    # --------------------------------------------------

    def connect_player(self):

        self.player.durationChanged.connect(
            self.position.setMaximum
        )

        self.player.positionChanged.connect(
            self.position.setValue
        )

    def play_selected(self, row=None, column=None):
        """Play the selected table row using its stored file path."""

        visible_row = (
            self.library.currentRow()
            if row is None
            else row
        )

        if visible_row < 0:
            return

        title_item = self.library.item(visible_row, 0)

        if title_item is None:
            return

        track_path = title_item.data(
            Qt.ItemDataRole.UserRole
        )

        if not track_path:
            return

        try:
            original_index = self.tracks.index(
                Path(track_path)
            )
        except ValueError:
            return

        self.play_track(original_index)

    def play_recent_track(self, item):

        track_path = item.data(
            Qt.ItemDataRole.UserRole
        )

        if not track_path:
            return

        try:
            original_index = self.tracks.index(
                Path(track_path)
            )
        except ValueError:
            return

        self.play_track(original_index)

    def play_track(self, index):

        if not 0 <= index < len(self.tracks):
            return

        self.current_index = index
        track = self.tracks[index]

        self.player.setSource(
            QUrl.fromLocalFile(str(track))
        )

        self.player.play()

        # Look up metadata by path, not by table row.
        track_info = next(
            (
                item
                for item in self.library_store.get_tracks()
                if Path(item["path"]) == track
            ),
            None,
        )

        if track_info is None:
            self.track_label.setText(track.stem)
            return

        title = track_info["title"]
        artist = track_info["artist"]

        self.track_label.setText(
            f"{title} — {artist}"
        )

        # Find the current visible row by its stored path.
        # This remains correct even after sorting.
        for row in range(self.library.rowCount()):

            title_item = self.library.item(row, 0)

            if title_item is None:
                continue

            visible_path = title_item.data(
                Qt.ItemDataRole.UserRole
            )

            if visible_path == str(track):
                self.library.selectRow(row)
                break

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


# --------------------------------------------------
# APPLICATION ENTRY POINT
# --------------------------------------------------

def main():

    app = QApplication(sys.argv)

    window = SonarSounds()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
