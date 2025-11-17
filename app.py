from flask import Flask, render_template, request, jsonify
from youtubesearchpython import VideosSearch

app = Flask(__name__)

def search_youtube(query, limit=12):
    try:
        vs = VideosSearch(query, limit=limit)
        items = vs.result().get("result", [])
        videos = []
        for it in items:
            vid_id = it.get("id") or (it.get("link") or "").split("watch?v=")[-1].split("&")[0]
            thumb = (it.get("thumbnails") or [{}])[0].get("url")
            videos.append({
                "title": it.get("title"),
                "link": it.get("link"),
                "id": vid_id,
                "thumbnail": thumb
            })
        return videos
    except Exception as e:
        return []

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/search", methods=["POST"])
def search():
    q = (request.form.get("q") or "").strip()
    if not q:
        return jsonify({"ok": False, "error": "empty"})
    vids = search_youtube(q, limit=18)
    return jsonify({"ok": True, "videos": vids})

if __name__ == "__main__":
    app.run(debug=True, port=5000)