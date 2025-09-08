#!/bin/bash

echo "========================================"
echo "AI Email Subject Line Generator"
echo "========================================"
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

# Check if requirements are installed
echo "Checking dependencies..."
if ! python3 -c "import streamlit" &> /dev/null; then
    echo "Installing dependencies..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to install dependencies"
        exit 1
    fi
fi

echo
echo "Starting AI Email Subject Line Generator..."
echo "The app will open in your default browser"
echo
echo "Press Ctrl+C to stop the application"
echo

# Run the Streamlit app
streamlit run app.py

