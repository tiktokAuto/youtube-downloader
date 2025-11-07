from flask import Flask, request, send_file, jsonify
import yt_dlp
import os
from pathlib import Path

app = Flask(__name__)
TEMP_DIR = Path("/tmp/yt_downloads")
TEMP_DIR.mkdir(exist_ok=True)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"})

@app.route('/download', methods=['GET'])
def download():
    url = request.args.get('url')
    if not url:
        return jsonify({"error": "URL required"}), 400
    
    try:
        ydl_opts = {
            'format': 'best[ext=mp4][height<=720]',
            'outtmpl': str(TEMP_DIR / '%(id)s.%(ext)s'),
            'quiet': True
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
        
        return send_file(filename, mimetype='video/mp4')
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
