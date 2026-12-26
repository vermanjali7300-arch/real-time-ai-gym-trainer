from pathlib import Path
import streamlit.components.v1 as components
import streamlit as st
import base64

FOLDER = Path(__file__).parent

SCROLL_JS = """
<script>
document.querySelectorAll('a[href^="#"]').forEach(a => a.onclick = e => {
  e.preventDefault();
  document.getElementById(a.hash.slice(1))?.scrollIntoView({behavior: "smooth"});
});
</script>
"""

def show_landing():
    html = (FOLDER / "hehe.html").read_text(encoding="utf-8")
    css = (FOLDER / "hehe.css").read_text(encoding="utf-8")
    html = html.replace("</head>", f"<style>{css}</style></head>")
    html = html.replace("</body>", SCROLL_JS + "</body>")
    for img in (FOLDER / "static").glob("*.png"):
        data = base64.b64encode(img.read_bytes()).decode()
        html = html.replace(f"/app/static/{img.name}", f"data:image/png;base64,{data}")
    video = FOLDER / "static" / "demo.mp4"
    if video.exists():
        data = base64.b64encode(video.read_bytes()).decode()
        html = html.replace("/app/static/demo.mp4", f"data:video/mp4;base64,{data}")
    else:
        st.warning("demo.mp4 is not in the static folder")
    st.markdown("""
    <style>
    header[data-testid="stHeader"] { display: none; }
    .block-container, [data-testid="stMainBlockContainer"] {
        max-width: 100% !important;
        padding: 0 !important;
    }
    iframe { width: 100% !important; height: 100vh !important; }
    [data-testid="stForm"] { max-width: 700px; margin: auto; }
    </style>
    """, unsafe_allow_html=True)
    components.html(html, height=700, scrolling=True)
    
   