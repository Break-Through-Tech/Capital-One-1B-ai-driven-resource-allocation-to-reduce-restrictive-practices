
import base64
import math
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.title("Our team")
HERE = Path(__file__).parent

TEAM = [
    {"name": "Joanna Gutierrez", "role": "UTRGV Computer Science Major", "photo": "../images/joanna.jpeg",
     "bio": "", "fact": "I have two schanuzers! 🐶"},
    {"name": "Bernardo", "role": "",
     "bio": "", "fact": ""},
    {"name": "Mahkei", "role": "",
     "bio": "", "fact": ""},
     {"name": "Hanna", "role": "",
     "bio": "", "fact": ""},
     {"name": "Sophia", "role": "",
     "bio": "", "fact": ""},
     {"name": "Arwah", "role": "",
     "bio": "", "fact": ""},
     {"name": "Kaylin", "role": "",
     "bio": "", "fact": ""}
]


def img_src(path):
    """The cards run in their own frame and can't read your files, so embed the image."""
    if not path:                      
        return None
    p = HERE / path
    if not p.is_file():               
        return None
    mime = "png" if p.suffix.lower() == ".png" else "jpeg"
    return f"data:image/{mime};base64,{base64.b64encode(p.read_bytes()).decode()}"

def card(m):
    name = m.get("name", "")
    role = m.get("role", "")
    bio  = m.get("bio", "")
    fact = m.get("fact", "")

    src = img_src(m.get("photo"))
    initials = "".join(w[0] for w in name.split())
    photo = f'<img src="{src}">' if src else f'<div class="initials">{initials}</div>'

    fact_html = f"<p><b>Fun fact:</b> {fact}</p>" if fact else ""
    return f"""
    <div class="card" onclick="this.classList.toggle('flipped')">
      <div class="inner">
        <div class="face front">{photo}
          <h3>{name}</h3><p class="role">{role}</p>
          <p class="hint">Click to flip</p></div>
        <div class="face back"><h3>{name}</h3>
          <p>{bio}</p>{fact_html}</div>
      </div>
    </div>"""
    

CSS = """
<style>
body { font-family: sans-serif; margin: 0; }
.grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; padding: 4px; }
.card { perspective: 1000px; height: 260px; cursor: pointer; }
.inner { position: relative; width: 100%; height: 100%;
         transition: transform 0.6s; transform-style: preserve-3d; }
.card.flipped .inner { transform: rotateY(180deg); }
.face { position: absolute; inset: 0; backface-visibility: hidden;
        border-radius: 12px; border: 1px solid #ddd; padding: 16px;
        display: flex; flex-direction: column; align-items: center;
        justify-content: center; text-align: center; background: white; }
.back { transform: rotateY(180deg); background: #f0f4f8; }
img, .initials { width: 100px; height: 100px; border-radius: 50%; object-fit: cover; }
.initials { background: #004879; color: white; display: flex;
            align-items: center; justify-content: center; font-size: 32px; }
h3 { margin: 10px 0 2px; } .role { color: #666; margin: 0; }
.hint { color: #999; font-size: 12px; }
</style>
"""

COLS = 3
rows = math.ceil(len(TEAM) / COLS)
html = CSS + '<div class="grid">' + "".join(card(m) for m in TEAM) + "</div>"
components.html(html, height=rows * 280 + 10)
