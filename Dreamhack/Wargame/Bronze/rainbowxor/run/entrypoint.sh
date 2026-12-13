#!/bin/sh
set -eu

SECRET_DIR=${SECRET_DIR:-/app/secret}
APP_PATH=${APP_PATH:-/app/app.py}

if [ ! -d "$SECRET_DIR" ]; then
  echo "ERROR: secret directory not found: $SECRET_DIR"
  exit 1
fi

if [ ! -f "$SECRET_DIR/pw.txt" ]; then
  echo "ERROR: pw.txt not found inside $SECRET_DIR"
  exit 1
fi

if [ ! -f "$SECRET_DIR/flag.txt" ]; then
  echo "ERROR: flag.txt not found inside $SECRET_DIR"
  exit 1
fi

echo "✅ Secrets found. Starting the Flask server..."
exec python -u "$APP_PATH"
