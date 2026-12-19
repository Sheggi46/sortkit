<p align="center"><img src="cover.png" width="480" alt="Sortkit"></p>

Показывает план сортировки и отменяет перенос, сохраняя изменённые файлы.

<p align="center"><a href="README.md">English</a> · <a href="https://github.com/Sheggi46">Все проекты</a></p>

![Предпросмотр, перенос двух файлов и восстановление по журналу.](media/demo.gif)

Анимация иллюстрирует локальный пример. Открой `media/replay.html` в браузере для пошагового просмотра. Предпросмотр, перенос двух файлов и восстановление по журналу.

## Быстрый запуск

Нужен Python 3.11 или новее. Выполни команды из корня проекта в отдельном окружении.

```sh
python -c "from pathlib import Path; p=Path('sample'); p.mkdir(); (p/'notes.pdf').touch(); (p/'photo.JPG').touch()"
python sortkit.py sample
```

```text
PREVIEW notes.pdf -> Documents/
PREVIEW photo.JPG -> Images/
```

Проверь план. Сначала выполни перенос, затем попробуй отмену.

```sh
python sortkit.py sample --apply
python sortkit.py sample --undo
```

## Скриншоты

<a href="media/terminal.png"><img width="49%" src="media/terminal.png" alt="Local command output"></a>
<a href="media/result.png"><img width="49%" src="media/result.png" alt="Final replay step"></a>

## Как пользоваться

Утилита раскладывает файлы по папкам. Команда `python sortkit.py sample` показывает план без изменений. Флаг `--apply` запускает перенос, а `--undo` возвращает файлы, если содержимое не менялось и старое имя свободно. Для нового запуска перенеси журнал `.sortkit.jsonl` за пределы папки. Сначала проверь на копии данных. Нужна файловая система с поддержкой жёстких ссылок.

## Тесты

Запусти `python -m unittest -v` из корня проекта. Для тестов не нужны токены.
