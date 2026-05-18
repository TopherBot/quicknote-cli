#!/usr/bin/env python3
"""quicknote-cli – create timestamped notes from the command line.

Usage:
    quicknote "Your note text"
    echo "Another note" | quicknote
"""
import argparse
import os
import sys
from datetime import datetime

def get_note_text() -> str:
    """Retrieve note text from CLI argument or stdin.
    Returns:
        str: The note content.
    """
    parser = argparse.ArgumentParser(prog='quicknote', add_help=False)
    parser.add_argument('text', nargs='*', help='Note text (optional if piping)')
    args, unknown = parser.parse_known_args()
    # If text supplied as argument, join them
    if args.text:
        return ' '.join(args.text).strip()
    # Otherwise, read from stdin (allow empty input)
    if not sys.stdin.isatty():
        return sys.stdin.read().strip()
    # No input provided
    parser.error('No note text provided. Use an argument or pipe from stdin.')

def ensure_notes_dir(path: str) -> None:
    """Create the notes directory if it doesn't exist.
    Args:
        path: Directory path to ensure.
    """
    try:
        os.makedirs(path, exist_ok=True)
    except Exception as exc:
        sys.exit(f'Error creating notes directory "{path}": {exc}')

def write_note(directory: str, content: str) -> str:
    """Write the note to a timestamped file.
    Args:
        directory: Target folder for notes.
        content: The note text.
    Returns:
        The full path of the created note file.
    """
    timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    filename = f"{timestamp}.txt"
    full_path = os.path.join(directory, filename)
    try:
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(content + '\n')
    except Exception as exc:
        sys.exit(f'Failed to write note: {exc}')
    return full_path

def main() -> None:
    note = get_note_text()
    notes_dir = os.path.join(os.getcwd(), 'notes')
    ensure_notes_dir(notes_dir)
    note_path = write_note(notes_dir, note)
    print(f'Note saved: {note_path}')

if __name__ == '__main__':
    main()
