#!/bin/bash
# Activate virtual environment
source /home/oditek/Desktop/REG_Server/venv/bin/activate

# Go to project folder
cd /home/oditek/Desktop/REG_Server

# Run gunicorn from the virtual environment
/home/oditek/Desktop/REG_Server/venv/bin/gunicorn -w 50  -t 300 -b 0.0.0.0:5001 app:app
