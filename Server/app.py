from flask import Flask, request, render_template
import os
from datetime import datetime

BASE_UPLOAD_FOLDER = "//home//oditek//Desktop//REG_Server//UploadFiles"
os.makedirs(BASE_UPLOAD_FOLDER,exist_ok=True)

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/oldupload',methods=['POST'])
def oldupload():
    file = request.files['file']
    file.save(os.path.join(BASE_UPLOAD_FOLDER,file.filename))
    return "Uploaded Sucessfully"

@app.route('/upload', methods=['POST'])
def upload():
    # Get file and optional camera_name from request
    file = request.files['file']
    camera_name = request.form.get('camera')  # e.g., "Axis203" or "Axis101"

    if not camera_name:
        return "Error: camera name not provided", 400

    # Create folder path based on camera and current date
    today = datetime.now().strftime("%Y-%m-%d")
    folder_path = os.path.join(BASE_UPLOAD_FOLDER, camera_name, today)
    os.makedirs(folder_path, exist_ok=True)

    # Save the file
    file_path = os.path.join(folder_path, file.filename)
    file.save(file_path)

    return f"Uploaded successfully to {file_path}"

#app.run(host='0.0.0.0', port=5000)
#gunicorn -w 4 -b 0.0.0.0:5000 app:app  //for running server
#curl -X POST -F "file=@video.mp4" -F "camera=Axis203" http://<server_ip>:5000/upload   /for uploading files
