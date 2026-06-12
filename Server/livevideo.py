from flask import Flask, jsonify
import requests,time,psutil,socket

app = Flask(__name__)

boot_time = psutil.boot_time()
hostname = socket.gethostname()
SERVER_IP = socket.gethostbyname(hostname)
ENGINE_URL = "http://127.0.0.1:9997"

#get camera stream Details
@app.route("/camera/<camera_id>")
def get_stream(camera_id):

    return jsonify({
        "camera_id": camera_id,
        "webrtc": f"https://{SERVER_IP}:8889/{camera_id}",
        "hls": f"http://{SERVER_IP}:8888/{camera_id}/index.m3u8",
        "rtsp": f"rtsp://{SERVER_IP}:8554/{camera_id}"
    })

#Get camera details list along with status
@app.route("/cameras")
def cameras():

    r = requests.get(
        f"{ENGINE_URL}/v3/paths/list"
    )
    paths = r.json()["items"]
    result = []

    for p in paths:
        result.append({
            "camera_id": p["name"],
            "status": "ONLINE" if p["ready"] else "OFFLINE"
        })
    return jsonify(result)

def get_engine_info():
    result = {
        "status": "DOWN",
        "total_cameras": 0,
        "online_cameras": 0,
        "offline_cameras": 0,
        "publishers": 0,
        "viewers": 0
    }

    try:
        # Paths
        paths = requests.get(
            f"{ENGINE_URL}/v3/paths/list",
            timeout=5
        ).json()

        total = paths.get("itemCount", 0)

        online = sum(
            1 for p in paths.get("items", [])
            if p.get("ready", False)
        )

        # RTSP Sessions
        sessions = requests.get(
            f"{ENGINE_URL}/v3/rtspsessions/list",
            timeout=5
        ).json()

        publishers = 0
        viewers = 0

        for s in sessions.get("items", []):
            state = s.get("state")

            if state == "publish":
                publishers += 1

            elif state == "read":
                viewers += 1

        result.update({
            "status": "UP",
            "total_cameras": total,
            "online_cameras": online,
            "offline_cameras": total - online,
            "publishers": publishers,
            "viewers": viewers
        })

    except Exception as e:
        result["error"] = str(e)

    return result

#get server and engine health details
@app.route("/health")
def health():

    vm = psutil.virtual_memory()
    disk = psutil.disk_usage('/')

    return jsonify({
        "server": {
            "status": "UP",
            "uptime_seconds": int(time.time() - boot_time),

            "cpu": {
                "usage_percent": psutil.cpu_percent(interval=1),
                "cores": psutil.cpu_count()
            },

            "memory": {
                "total_gb": round(vm.total / 1024**3, 2),
                "used_percent": vm.percent
            },

            "disk": {
                "total_gb": round(disk.total / 1024**3, 2),
                "used_percent": disk.percent
            },

           # "load_average": psutil.getloadavg()
        },

        "Engine": get_engine_info()
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)