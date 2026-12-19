<p align="center"><img src="cover.png" width="480" alt="Sortkit"></p>

<p align="center"><strong>Preview a folder cleanup and undo moves without overwriting edited files.</strong></p>

<p align="center">Python 3.11+ · Python CLI · pathlib</p>

<p align="center"><a href="#quick-start">Quick start</a> &nbsp; · &nbsp; <a href="#screenshots">Screenshots</a> &nbsp; · &nbsp; <a href="README.ru.md">Русский</a></p>

![Preview two moves, sort the sample folder and restore both files from the journal.](media/demo.gif)

*Illustrated replay of local sample data.* Preview two moves, sort the sample folder and restore both files from the journal.

## Quick start

Run from the repository root with Python 3.11 or later. Only the standard library is needed. Start with a new sample directory.

```sh
python -c "from pathlib import Path; p=Path('sample'); p.mkdir(); (p/'notes.pdf').touch(); (p/'photo.JPG').touch()"
python sortkit.py sample
```

```text
PREVIEW notes.pdf -> Documents/
PREVIEW photo.JPG -> Images/
```

Review the plan before applying it. Try each command separately.

```sh
python sortkit.py sample --apply
python sortkit.py sample --undo
```

## Screenshots

<a href="media/terminal.png"><img width="49%" src="media/terminal.png" alt="Local command output"></a>
<a href="media/result.png"><img width="49%" src="media/result.png" alt="Final replay step"></a>

The first image shows formatted output from a local run. The second shows the last step of the replay.

Open [media/replay.html](media/replay.html) locally to move through the example with the arrow keys. This walkthrough uses fixed data and makes no network requests.

## File handling

- Only regular files in the top level are considered. Dotfiles, symbolic links and unknown extensions are skipped. The five groups are Documents, Images, Archives, Audio and Video.
- Each move creates a hard link before removing the old name. Existing targets are never overwritten. Use a local filesystem with hard links such as NTFS or ext4.
- Apply records completed moves and SHA-256 checksums in `.sortkit.jsonl`. Undo skips edited files and occupied original paths. It leaves the journal and empty folders in place. Move the journal outside the folder before starting a new batch.
- Work on a backup in a trusted, idle directory. A batch is not atomic. After an interruption check both locations and the journal before continuing.

## Tests

Run `python -m unittest -v` from the repository root. [View tests](test_sortkit.py)

**Covered scenarios**
Preview mode, round trips, edited files and collisions during moves and restores.

---

[All projects](https://github.com/Sheggi46) · [Source](sortkit.py) · [Report an issue](https://github.com/Sheggi46/sortkit/issues)
