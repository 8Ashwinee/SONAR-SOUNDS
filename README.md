# SONAR SOUNDS

<p align="center">

**OPEN SOURCE. OPEN SOUND.**

*Your music. Your tools. Your control.*

</p>

SONAR SOUNDS is a free, open-source, local-first music platform built to bring music listening and creative audio tools together in one place.

Our vision is to create a desktop music environment where you can **Listen. Edit. Create. Remix.**

Built with Python and PySide6, SONAR SOUNDS is designed to grow into a complete music player and creative audio workstation.

## Project Status

🚧 **Early Development — Pre-release**

SONAR SOUNDS is actively being developed. The current version focuses on the desktop application foundation, music library, metadata handling, and playback.

Features listed as planned are not yet implemented.

## Current Features

- **Music Library** — Import and organize local music files.
- **Audio Playback** — Play, pause, and navigate between tracks.
- **Metadata Reading** — Read available track information using Mutagen.
- **Home Dashboard** — View your music library and recently added tracks.
- **Workspace Navigation** — Switch between the application's main sections.
- **Local-first Design** — Keep your music library and application data on your device.

## Vision and Roadmap

SONAR SOUNDS aims to bring several creative audio experiences together.

| Feature | Status |
|---|---|
| Desktop application foundation | In progress |
| Music library | Foundation implemented |
| Audio playback | Foundation implemented |
| Metadata handling | Implemented |
| Search and filtering | Planned |
| Playlist management | Planned |
| Audio editor | Planned |
| Advanced synthesizer | Planned |
| MIDI studio | Planned |
| Multitrack arrangement | Planned |
| Audio export | Planned |
| Android application | Future goal |
| macOS and iOS support | Future goal |

The roadmap may evolve as development and community contributions progress.

## Technology Stack

- **Language:** Python
- **UI Framework:** PySide6
- **Audio Playback:** Qt Multimedia
- **Metadata:** Mutagen
- **Library Storage:** SQLite
- **Testing:** pytest
- **Version Control:** Git and GitHub

## Getting Started

### Requirements

- Python 3.10 or newer
- Git
- Windows for the currently developed desktop application

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/8Ashwinee/SONAR-SOUNDS.git
cd SONAR-SOUNDS
```

**2. Create a virtual environment**

```powershell
py -m venv .venv
```

**3. Install the project and development dependencies**

```powershell
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
```

**4. Launch SONAR SOUNDS**

```powershell
.\.venv\Scripts\python.exe -m sonar_sounds.main
```

## Running Tests

To run the test suite:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

## Contributing

SONAR SOUNDS is an open-source project, and contributions are welcome!

You can help by:

- Fixing bugs.
- Developing new features.
- Improving the user interface.
- Writing tests and documentation.
- Reviewing code and suggesting improvements.

Check our contribution guidelines before getting started:

[Read CONTRIBUTING.md](CONTRIBUTING.md)

You can also browse current tasks and ideas:

[Explore GitHub Issues](https://github.com/8Ashwinee/SONAR-SOUNDS/issues)

Issues labelled `good first issue` are a good place to start.

## Project Principles

- **Open Source:** Build in the open and welcome community contributions.
- **Local First:** Respect users' control over their own music and data.
- **Accessible:** Keep the project free and approachable.
- **Maintainable:** Prefer clean architecture and understandable code.
- **Creative Freedom:** Build tools that help people explore and create sound.

## License

See the repository for license information.

## Join the Project

Whether you're a developer, music enthusiast, designer, or someone who wants to help improve the project, you're welcome here.

**SONAR SOUNDS**

*OPEN SOURCE. OPEN SOUND.*

Your music. Your tools. Your control.