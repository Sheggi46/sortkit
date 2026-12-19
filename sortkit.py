"""Preview, apply and reverse one level of file organization."""
import argparse
import hashlib
import json
import os
from pathlib import Path

GROUPS = {
    "Images": "png jpg jpeg webp gif heic svg",
    "Documents": "pdf docx txt md xlsx csv pptx",
    "Archives": "zip rar 7z tar gz",
    "Audio": "mp3 flac wav m4a",
    "Video": "mp4 mov mkv webm",
}
BY_EXT = {ext: group for group, items in GROUPS.items() for ext in items.split()}


def plan(root):
    for src in sorted(root.iterdir()):
        group = BY_EXT.get(src.suffix.lower()[1:])
        if group and not src.name.startswith(".") and src.is_file() and not src.is_symlink():
            yield src, root / group / src.name


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def move(src, dst):
    # Exclusive creation even when another process writes after preview.
    os.link(src, dst)
    src.unlink()


def run(root, apply=False, undo=False):
    journal = root / ".sortkit.jsonl"
    if undo:
        if journal.is_symlink() or not journal.is_file():
            raise ValueError("No regular journal found")
        entries = journal.read_text(encoding="utf8").splitlines()
        for line in reversed(entries):
            name, checksum = json.loads(line)
            if not name or Path(name).name != name or ":" in name or name.startswith("."):
                raise ValueError("Invalid journal entry")
            dst = root / name
            src = root / BY_EXT[dst.suffix.lower()[1:]] / name
            if (src.parent.resolve() != src.parent or src.is_symlink()
                    or not src.is_file() or os.path.lexists(dst) or digest(src) != checksum):
                print("SKIP   ", name)
                continue
            move(src, dst)
            print("RESTORE", name)
        return

    if apply and os.path.lexists(journal):
        raise ValueError("Archive .sortkit.jsonl before starting a new batch")
    batch = []
    for src, dst in plan(root):
        if (dst.parent.resolve() != dst.parent or os.path.lexists(dst)
                or (dst.parent.exists() and not dst.parent.is_dir())):
            print("SKIP   ", src.name)
            continue
        print("MOVE   " if apply else "PREVIEW", src.name, "->", dst.parent.name + "/")
        batch.append((src, dst))
    if apply and batch:
        with journal.open("x", encoding="utf8") as log:
            for src, dst in batch:
                dst.parent.mkdir(exist_ok=True)
                checksum = digest(src)
                move(src, dst)
                print(json.dumps([src.name, checksum]), file=log, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--apply", action="store_true")
    modes.add_argument("--undo", action="store_true")
    args = parser.parse_args()
    try:
        run(args.folder.resolve(strict=True), args.apply, args.undo)
    except (OSError, ValueError, KeyError) as error:
        parser.error(str(error))
