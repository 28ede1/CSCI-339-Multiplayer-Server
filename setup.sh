#!/usr/bin/env bash

set -e

cd "$(dirname "$0")"

echo "Creating virtual environment..."
python3 -m venv .venv

echo "Installing dependencies..."
.venv/bin/python -m pip install -r requirements.txt

echo "Setup complete!"