# TODO App

TODO App is a small, terminal-based task list. Add tasks, mark them complete, and remove them when they are no longer needed. Your tasks are saved locally as JSON.

The latest release is available on the [Releases page](https://github.com/MohammedMeeranMohiuddin/TODO-App/releases).

## Features

- View tasks and their completion status
- Add tasks
- Mark tasks as complete
- Remove tasks
- Save tasks between runs locally as JSON

## Install on Windows

Download [TODO-App.exe](https://github.com/MohammedMeeranMohiuddin/TODO-App/releases/latest/download/TODO-App.exe) from the latest release and run it. Tasks are saved in `%APPDATA%\TODO-App\data.json`.

## Install on macOS

[Download TODO-App-v1.0.0.dmg](https://github.com/MohammedMeeranMohiuddin/TODO-App/releases/download/v1.0.0/TODO-App-v1.0.0.dmg), then:

1. Open the downloaded DMG in Finder.
2. Copy both the `TODO-App` folder and `Launch-TODO-App.command` to a location on your Mac. Keep them together.
3. Double-click `Launch-TODO-App.command`. The app runs in Terminal.

## Run from source

You need Python 3.10 or later. In Terminal, go to the project folder and run:

```sh
python3 TODO.py
```

The application uses only Python's standard library; no packages need to be installed.

## Technologies

- Python
- JSON for local task storage
- PyInstaller for the bundled macOS executable

## Limitations and future plans

This version is a command-line application rather than a graphical app. Tasks are stored locally for the current user and are not synchronized between devices.
