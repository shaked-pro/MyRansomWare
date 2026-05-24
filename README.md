# RansomWare-like  Project

A Python-based file encoder that converts files into Base64-encoded JSON objects and restores them later.

## Features

- Encodes any file type:
  - txt
  - jpg / png
  - pdf
  - zip
  - executables
  - etc.

- Stores:
  - SHA256 hash of original filename
  - Base64 encoded file content

- Restores files from JSON backups

- Works universally using binary file handling

---

## Technologies

- Python 3
- hashlib
- base64
- json
- os

---

## How It Works

use main.py to encode files using a local path on your pc 
use restore.py to retrieve the files back 