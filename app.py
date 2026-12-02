import os 
from flask import Flask, render_template_string, url_for
app = Flask(__name__)

@app.route('/')
def index():
    bg_url = url_for('static', filename='backdrop.jpeg')
    html = f"""
    <!DOCTYPE html>
    <html> lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>i'm sorry princess</title>
        <style>
           *{{ box-sizing: border-box;}} 
           body {{
              margin: 0;
              min-height: 100vh;
              display: flex;
              align-items: center;
              justify-content: center;
              padding: 20px;
              font-family: Arial, sans-serif;
              background-image:
               linear-gradient(rgba(25, 10, 16, 0.52), rgba(25, 10, 16, 0.52)), url('{bg_url}');
               url('{bg_url}');
               backgroud-size: cover;
               background-position: center;
               background-attachment: fixed;
           }}
        .card {{
            max-width: 460px;
            width: 100%;
            background: rgba(255, 255, 255, 0.92);
            border-radius: 20px;
            padding: 30px 24px;
            text-align: center;
            color: #2b141b;  
        }}
        button {{
            margine-top: 14px;
            padding: 12px 22px;
            border: none;
            border-radius: 999px;
            background: #d6336c;
            color: #ffffff;
            cursor: pointer;
        }}
        cursor: pointer;
    }}
  </style>
</head>
<body>
  <div class="card">
    <h1>kusema ukweli "Mercy" am sorry</h1>
    <p>
    i just want to take it from my heart'siwezi servive bila kukuongelesha i mean...............
    </p>
    <p>
    tangu nianze kukuongelesha everything around this world has been so much better...............
    </p>
    <p>
    i just want to say thank you for being there for me 🫂🫂🫂🫂
    </p>
    <button onclick="window.location.href='/forgive'">CONTINUE</button>
    </p>
  </div>
</body>
</html>"""
    return render_template_string(html)

@app.route('/forgive')
def forgive():
    forgive_bg_url = url_for('static', filename='fogivedrop.jpeg')
    card_img_url = url_for('static', filename='kitty.jpeg')
    song_url = url_for('static', filename='song.mp3')
    video_url = url_for('static', filename='video.mp4')
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Have You Forgiven Me?</title>
  <style>
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 20px;
      font-family: Arial, sans-serif;
      background-image: linear-gradient(rgba(25, 10, 16, 0.52), rgba(25, 10, 16, 0.52)), url('{forgive_bg_url}');
      background-size: cover;
      background-position: center;
      background-attachment: fixed;
      overflow: hidden;
    }}
    .card {{
      max-width: 460px;
      width: 100%;
      background: rgba(255, 255, 255, 0.92);
      border-radius: 20px;
      padding: 30px 24px;
      text-align: center;
      color: #2b141b;
      position: relative;
    }}
    .card-photo {{
      width: 100%;
      max-height: 220px;
      object-fit: cover;
      border-radius: 14px;
      margin: 14px 0 6px;
    }}
    .actions {{
      margin-top: 16px;
      display: flex;
      justify-content: center;
      gap: 14px;
      min-height: 52px;
      position: relative;
    }}
    button {{
      padding: 12px 24px;
      border: none;
      border-radius: 999px;
      font-weight: bold;
      cursor: pointer;
    }}
    #yesBtn {{
      background: #2e8b57;
      color: #ffffff;
    }}
    #noBtn {{
      background: #d6336c;
      color: #ffffff;
      position: relative;
      transition: transform 0.15s ease;
    }}
    #reply {{
      margin-top: 18px;
      font-weight: bold;
      color: #2b141b;
    }}
  </style>
</head>
<body>
  <div class="card">
    <h1>Have you forgiven me?</h1>
    <p>Take your time, Mercy—I just wanted to ask honestly.</p>
    <img src="{card_img_url}" alt="Special memory" class="card-photo">
    <div class="actions">
      <button id="yesBtn" onclick="sayYes()">Yes</button>
      <button id="noBtn" onmouseover="dodgeNo()" ontouchstart="dodgeNo()" onclick="dodgeNo()">No</button>
    </div>
    <div id="reply"></div>
  </div>

  <script>
    function dodgeNo() {{
      const btn = document.getElementById("noBtn");
      const maxX = 130;
      const maxY = 120;
      const x = Math.floor(Math.random() * (maxX * 2)) - maxX;
      const y = Math.floor(Math.random() * (maxY * 2)) - maxY;
      btn.style.transform = `translate(${{x}}px, ${{y}}px)`;
    }}
function sayYes() {{
      window.location.href = "/celebrate";
    }}
    
  </script>
</body>
</html>"""
    return render_template_string(html)
   
@app.route('/celebrate')
def celebrate():
    bg_url = url_for('static', filename='fogivedrop.jpeg')
    song_url = url_for('static', filename='song.mp3')
    video_url = url_for('static', filename='video.mp4')
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Thank You</title>
  <style>
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 20px;
      font-family: Arial, sans-serif;
      background-image: linear-gradient(rgba(25, 10, 16, 0.55), rgba(25, 10, 16, 0.55)), url('{bg_url}');
      background-size: cover;
      background-position: center;
      background-attachment: fixed;
    }}
    .card {{
      max-width: 480px;
      width: 100%;
      background: rgba(255, 255, 255, 0.94);
      border-radius: 20px;
      padding: 28px 24px;
      text-align: center;
      color: #2b141b;
    }}
    video {{
      width: 100%;
      max-height: 300px;
      border-radius: 14px;
      margin-top: 14px;
      background: #000000;
    }}
  </style>
</head>
<body>
  <div class="card">
    <h1> Thank you so much!
          alafu usinyamaze 
          talk to me</h1>
    <p>I Wesley promise to do better.</p>
<video id="loopVideo" src="{video_url}" autoplay loop controls playsinline></video>
  </div>

<script>
    window.addEventListener("DOMContentLoaded", () => {{
      const vid = document.getElementById("loopVideo");
      vid.play().catch(() => {{
        document.addEventListener("click", () => {{
          vid.play().catch(() => {{}});
        }}, {{ once: true }});
      }});
    }});
  </script>
</body>
</html>"""
    return render_template_string(html)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host="0.0.0.0", port=port)
