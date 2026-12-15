
import soundfile as sf
import librosa
import numpy as np
from pathlib import Path

FOLDER = Path(__file__).parent
SPEED = 1.6

FORMATS = {
    ".wav", ".mp3", ".ogg", ".flac",
    ".m4a", ".aiff", ".aif"
}

for source in FOLDER.iterdir():
    if source.suffix.lower() not in FORMATS:
        continue

    if source.stem.endswith("_x"):
        continue

    output = source.with_name(source.stem + "_x.ogg")

    print(f"Processing: {source.name}")

    try:
        audio, sr = sf.read(source, dtype="float32", always_2d=True)

        # Convert channels for librosa
        audio = audio.T

        # Stretch without changing pitch
        stretched = librosa.effects.time_stretch(
            audio,
            rate=SPEED
        )

        # Restore original channel layout
        stretched = stretched.T

        sf.write(output, stretched, sr, format="OGG", subtype="VORBIS")

        print(f"  Done: {output.name}")

    except Exception as e:
        print(f"  FAILED: {e}")

print("\nFinished.")
