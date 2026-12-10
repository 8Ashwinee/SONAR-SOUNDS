
from pathlib import Path

from mutagen import File
from mutagen import MutagenError


def read_metadata(file_path):
    """Read music metadata without modifying the audio file."""

    path = Path(file_path)

    metadata = {
        "title": path.stem,
        "artist": "Unknown Artist",
        "album": "Unknown Album",
        "duration": 0.0,
    }

    try:
        audio = File(path, easy=True)

        if audio is None:
            return metadata

        tags = audio.tags or {}

        for field in ("title", "artist", "album"):
            value = tags.get(field)

            if value:
                text = str(value[0]).strip()
                if text:
                    metadata[field] = text

        if audio.info and audio.info.length:
            metadata["duration"] = round(audio.info.length, 2)

    except (OSError, ValueError, TypeError, MutagenError):
        pass

    return metadata

