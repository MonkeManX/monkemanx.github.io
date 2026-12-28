"""Remove GPS data from every photo and video in the repository, in place.

Pictures and sound are not re-encoded; other camera data (date, model) is kept.
Runs from ./hugo, or by hand inside nix-shell: python strip_gps.py
"""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKIP = {"public", "resources", "node_modules"}
TYPES = {".jpg", ".jpeg", ".png", ".webp", ".avif", ".heic", ".tif", ".tiff", ".gif", ".mp4", ".mov", ".m4v"}
HAS_GPS = "$gpslatitude or $gpslongitude or $gpsposition or $gpscoordinates"
REMOVE = ["-gps:all=", "-xmp:gps*=", "-keys:gpscoordinates=", "-itemlist:gpscoordinates=", "-userdata:gpscoordinates=",
          "-userdata:locationinformation="]


def media_files(root=ROOT):
    """All photos and videos with a signature that changes when the file does."""
    found = {}
    for folder, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP and not d.startswith(".")]
        for name in names:
            path = os.path.join(folder, name)
            if os.path.splitext(name)[1].lower() in TYPES and not os.path.islink(path):
                try:
                    info = os.stat(path)
                except FileNotFoundError:
                    continue
                found[path] = (info.st_mtime_ns, info.st_size)
    return found


def exiftool(options, files):
    try:
        return subprocess.run(["exiftool", "-m", "-q", "-q", *options, "-@", "-"], input="\n".join(files),
                              capture_output=True, text=True, start_new_session=True)
    except FileNotFoundError:
        raise RuntimeError("exiftool not found; start through ./hugo or inside nix-shell") from None


def with_gps(files):
    if not files:
        return []
    return exiftool(["-if", HAS_GPS, "-p", "$directory/$filename"], files).stdout.splitlines()


def strip(files):
    """Clean the files. Returns False if any of them still contains GPS data."""
    dirty = with_gps(sorted(files))
    if not dirty:
        return True
    result = exiftool(["-overwrite_original", *REMOVE], dirty)
    left = set(with_gps(dirty))
    for path in dirty:
        state = "ERROR: could not remove GPS data from" if path in left else "removed GPS data from"
        print(f"[gps] {state} {os.path.relpath(path, ROOT)}", flush=True)
    if left:
        print(result.stderr.strip(), file=sys.stderr, flush=True)
    return not left


def watch(stop, interval=3):
    """Clean everything once, then every new or changed file as soon as it stops changing."""
    done, previous = {}, media_files()
    while not stop.is_set():
        current = media_files()
        ready = [p for p, sig in current.items() if previous.get(p) == sig and done.get(p) != sig]
        if ready:
            try:
                strip(ready)
            except (OSError, RuntimeError) as exc:
                print(f"[gps] ERROR: {exc}", file=sys.stderr, flush=True)
                return
            done.update((p, current[p]) for p in ready)
        previous = current
        stop.wait(interval)


if __name__ == "__main__":
    try:
        raise SystemExit(0 if strip(media_files()) else 1)
    except RuntimeError as exc:
        raise SystemExit(f"[gps] ERROR: {exc}")
