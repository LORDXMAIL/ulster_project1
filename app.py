import os
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

VIDEOS = [
    {
        "id": 1,
        "title": "Sample Short Clip",
        "url": "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerBlazes.mp4",
        "likes": 0,
    }
]


@app.get("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.get("/")
def home():
    return render_template("index.html", videos=VIDEOS)


@app.get("/api/videos")
def list_videos():
    return jsonify(VIDEOS), 200


@app.post("/api/videos")
def add_video():
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    url = (data.get("url") or "").strip()
    if not title or not url:
        return jsonify({"error": "title and url are required"}), 400

    new_video = {
        "id": len(VIDEOS) + 1,
        "title": title,
        "url": url,
        "likes": 0,
    }
    VIDEOS.append(new_video)
    return jsonify(new_video), 201


@app.post("/api/videos/<int:video_id>/like")
def like_video(video_id):
    for video in VIDEOS:
        if video["id"] == video_id:
            video["likes"] += 1
            return jsonify(video), 200
    return jsonify({"error": "video not found"}), 404


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port)