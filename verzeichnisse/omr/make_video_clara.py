"""16:9 product video with Clara's voice for the directory listings (owner 21.12.2026:
swap the silent version for the Clara version after 27.12.). The six gallery slides change
on the sentences of the take (Scribe word times, 28.12.2026), then the end card; 0.5 s
crossfades, no circles. Reuses end_card() from make_video.py.
"""

import subprocess
from pathlib import Path

from make_video import FADE, HERE, SLIDES, end_card

OUT = HERE / "video"
VOICE = OUT / "clara-take.mp3"
# Sentence starts in the take (s): Kunden scannen, Dein Team, Logo, Du siehst, legst, 14 Tage.
CUTS = [5.36, 13.04, 20.08, 22.6, 24.76, 28.04]
LEAD = 0.25  # the picture changes just before the sentence
TAIL = 1.2  # end card stays after the last word


def main():
    voice_len = float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(VOICE)],
        capture_output=True, text=True, check=True).stdout)
    total = voice_len + TAIL
    starts = [0.0] + [c - LEAD for c in CUTS]
    card = OUT / "endcard.png"
    end_card(card)
    frames = SLIDES + [card]
    durs = [b - a for a, b in zip(starts, starts[1:] + [total])]
    assert durs[-1] >= 3.0, durs
    inputs = []
    for f, dur in zip(frames, durs):
        inputs += ["-loop", "1", "-t", f"{dur + FADE:.2f}", "-framerate", "30", "-i", str(f)]
    parts, last, offset = [], "0:v", 0.0
    for i in range(1, len(frames)):
        offset += durs[i - 1]
        parts.append(f"[{last}][{i}:v]xfade=transition=fade:duration={FADE}:offset={offset - FADE / 2:.2f}[x{i}]")
        last = f"x{i}"
    parts.append(f"[{last}]format=yuv420p,fps=30[v]")
    parts.append(f"[{len(frames)}:a]apad,atrim=0:{total:.2f},loudnorm=I=-16:TP=-1.5[a]")
    out = OUT / "produktvideo-clara.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inputs, "-i", str(VOICE),
                    "-filter_complex", ";".join(parts), "-map", "[v]", "-map", "[a]",
                    "-t", f"{total:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-r", "30", "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
                    "-movflags", "+faststart", str(out)], check=True)
    print(out, out.stat().st_size // 1024, "KB", f"{total:.1f}s", [round(d, 2) for d in durs])


if __name__ == "__main__":
    main()
