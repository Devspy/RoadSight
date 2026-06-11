from flask import Flask, jsonify
import requests

app = Flask(__name__)

SERVER_IP = "10.30.30.30"

@app.route("/camera/<camera_id>")
def get_stream(camera_id):

    return jsonify({
        "camera_id": camera_id,
        "webrtc": f"https://{SERVER_IP}:8889/{camera_id}",
        "hls": f"http://{SERVER_IP}:8888/{camera_id}/index.m3u8",
        "rtsp": f"rtsp://{SERVER_IP}:8554/{camera_id}"
    })

@app.route("/cameras")
def cameras():

    r = requests.get(
        "http://localhost:9997/v3/paths/list"
    )

    paths = r.json()["items"]
    result = []

    for p in paths:
        result.append({
            "camera_id": p["name"],
            "status": "ONLINE" if p["ready"] else "OFFLINE"
        })

    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)