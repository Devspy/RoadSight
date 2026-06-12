import subprocess
import time

#CAMERA_RTSP = "rtsp://admin:Admin@123@10.30.30.49/1"
CAMERA_RTSP = "rtsp://admin:MyOditek123@@10.30.30.51"
SERVER_RTSP = "rtsp://10.30.30.30:8554/camera004"

while True:
    try:
        #subprocess.run([
        #    "ffmpeg",
        #     "-rtsp_transport","tcp", "-i",CAMERA_RTSP,"-c","copy","-f","rtsp",SERVER_RTSP
        #])
        #subprocess.run([
        #    "ffmpeg","-rtsp_transport", "tcp","-i", CAMERA_RTSP,"-c:v", "libx264","-preset", "veryfast","-c:a", "aac","-f", "rtsp",
         #   "-rtsp_transport", "tcp",SERVER_RTSP
        #])
        subprocess.run([
           # "ffmpeg","-rtsp_transport", "tcp","-i", CAMERA_RTSP,"-c", "copy","-f", "rtsp",
            #"-rtsp_transport", "tcp",SERVER_RTSP
            "ffmpeg",
            "-rtsp_transport", "tcp",
            "-i", CAMERA_RTSP,

            "-c:v", "libx264",
            "-preset", "veryfast",
            "-tune", "zerolatency",

            "-g", "30",
            "-keyint_min", "30",
            "-sc_threshold", "0",

            "-b:v", "4M",
            "-maxrate", "4M",
            "-bufsize", "8M",

            "-c:a", "aac",

            "-f", "rtsp",
            "-rtsp_transport", "tcp",
            SERVER_RTSP
        ])

    except Exception as e:
        print(e)

    print("Reconnecting in 5 seconds..")
    time.sleep(5)