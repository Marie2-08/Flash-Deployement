#!/bin/bash
# prepare.sh - bereidt de Linux-server voor op de Flask-applicaties
set -e

REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
BASE_DIR="$HOME/flask_apps"
VENV_DIR="$BASE_DIR/venv"

echo "== 1. Linux-pakketten installeren =="
sudo apt update
sudo apt install -y git python3 python3-pip python3-venv

echo "== 2. Folders maken =="
mkdir -p "$BASE_DIR/logs" "$BASE_DIR/run"

echo "== 3. Virtual environment maken =="
python3 -m venv "$VENV_DIR"

echo "== 4. Dependencies installeren =="
source "$VENV_DIR/bin/activate"
python -m pip install --upgrade pip
python -m pip install -r "$REPO_DIR/requirements.txt"

echo "== 5. Controle =="
python -c "import flask, requests, geopy, folium, cryptography; print('Alle modules OK')"
deactivate

echo "Prep klaar. Venv: $VENV_DIR"
