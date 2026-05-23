#!/bin/bash
# AI Trading System - quick start script.
# Activates a virtual environment (if present) and launches the Streamlit app.

set -e

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

echo "Starting AI Trading System..."

# Activate a local virtual environment if one exists.
if [ -d "venv" ]; then
    echo "Activating virtual environment (venv)..."
    source venv/bin/activate
elif [ -d ".venv" ]; then
    echo "Activating virtual environment (.venv)..."
    source .venv/bin/activate
else
    echo "No virtual environment found - using the current Python environment."
fi

echo "Launching Streamlit dashboard at http://localhost:8501"
echo "Press Ctrl+C to stop."
echo "---"

streamlit run app/main.py --server.port 8501 --server.address 0.0.0.0
