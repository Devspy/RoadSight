#!/bin/bash
# Activate virtual environment
source /home/oditek/Desktop/flask_project/venv/bin/activate

# Go to project folder
cd /home/oditek/Desktop/flask_project

# Run Gunicorn with 4 workers
/home/oditek/Desktop/flask_project/venv/bin/gunicorn -w 4 -b 0.0.0.0:5000 app:app \
    --access-logfile logs/access.log \
    --error-logfile logs/error.log