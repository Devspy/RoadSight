#!/bin/bash
# Activate virtual environment
source /home/oditek/Desktop/RoadSight/Server/venv/bin/activate

# Go to project folder
cd /home/oditek/Desktop/RoadSight/Server


# Run gunicorn from the virtual environment
/home/oditek/Desktop/RoadSight/Server/venv/bin/gunicorn -w 50  -t 300 -b 0.0.0.0:5000 app:app
