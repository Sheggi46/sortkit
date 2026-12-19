![Sortkit · Python CLI](cover.png)

# Sortkit

Preview a folder cleanup, move files by extension and undo a batch. Python 3.11+ with the standard library only.

## Try it on sample files

From this repository, create a fresh test directory.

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

## What happens to your files

- Only regular files in the top level are considered. Dotfiles, symbolic links and unknown extensions are skipped. The five groups are Documents, Images, Archives, Audio and Video.
- Each move creates a hard link before removing the old name. Existing targets are never overwritten. Use a local filesystem with hard links such as NTFS or ext4.
- Apply records completed moves and SHA-256 checksums in `.sortkit.jsonl`. Undo skips edited files and occupied original paths. It leaves the journal and empty folders in place. Move the journal outside the folder before starting a new batch.
- Work on a backup in a trusted, idle directory. A batch is not atomic. After an interruption check both locations and the journal before continuing.

Run `python -m unittest -v` to test the preview, round trip and conflict handling in temporary folders.

## По-русски

Утилита раскладывает файлы по папкам. Команда `python sortkit.py sample` показывает план без изменений. Флаг `--apply` запускает перенос, а `--undo` возвращает файлы, если содержимое не менялось и старое имя свободно. Для нового запуска перенеси журнал `.sortkit.jsonl` за пределы папки. Сначала проверь на копии данных. Нужна файловая система с поддержкой жёстких ссылок.
