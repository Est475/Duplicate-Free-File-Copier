# Duplicate-Free File Copier

This is a lightweight Python tool with a graphical interface that lets you copy files from a source folder to a destination folder while automatically avoiding name conflicts by renaming duplicates.

## Features

- GUI folder selection using `tkinter`
- Non-recursive copying of files
- Automatically renames files if duplicates exist in the destination folder
- Preserves metadata using `shutil.copy2`
- Clean terminal feedback during execution

## Requirements

- Python 3.x

## Installation

Just run the script using Python:

```bash
python outil_collage.py
