# quicknote-cli

A **tiny** command‑line utility that creates a timestamped note file in a `notes/` directory.

## Features
- One‑liner command to capture a note.
- Automatic folder creation.
- Human‑readable filenames like `2024-05-18_14-32-07.txt`.
- Cross‑platform (works on Windows, macOS, Linux).

## Installation
```bash
# Clone the repo (or copy the single file)
git clone https://github.com/yourusername/quicknote-cli.git
cd quicknote-cli
# (Optional) create a virtual environment
python -m venv .venv && source .venv/bin/activate
# Install dependencies (none needed for the core version)
```

You can also just copy `quicknote.py` to a folder in your `PATH` and make it executable.

## Usage
```bash
# Create a note with the given text
default$ quicknote "Remember to review PR #42"
# Or pipe from stdin
$ echo "Idea: add dark mode" | quicknote
```

The note will be saved under `notes/` with a timestamped filename.

## License
MIT – see the `LICENSE` file (included in the repository).