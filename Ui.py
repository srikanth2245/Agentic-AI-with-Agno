import streamlit as st
from youtube_analyzer import build_youtube_agent

st.set_page_config(page_title="Youtube Video Analyzer", layout="centered")

st.title("🎥 AI Youtube Video Analyzer")

from urllib.parse import urlparse
import re


def video_id(url):
    try:
        u = urlparse(url.strip())
        from urllib.parse import parse_qs

        if u.scheme != "https":
            return None
        if u.hostname == "youtu.be":
            key = u.path.strip("/")
        elif u.hostname in ("youtube.com", "www.youtube.com", "m.youtube.com"):
            key = (
                parse_qs(u.query).get("v", [""])[0]
                if u.path == "/watch"
                else u.path.removeprefix("/shorts/")
            )
        else:
            return None
        return key if re.fullmatch(r"[A-Za-z0-9_-]{11}", key) else None
    except ValueError:
        return None


url = st.text_input("YouTube link")
st.caption(
    "Try a short captioned video first. Long transcripts may exceed your Groq token budget."
)
if st.button("Analyze video"):
    key = video_id(url)
    if not key:
        st.warning("Enter a valid HTTPS YouTube video link.")
    else:
        with st.spinner("Analyzing video..."):
            try:
                agent = build_youtube_agent()
                result = agent.run(
                    f"Analyze this video: https://www.youtube.com/watch?v={key}"
                )
                if result and result.content:
                    st.markdown(result.content)
                else:
                    st.warning("No report returned. Check the captions and API limits.")
            except Exception as exc:
                st.error(
                    f"Analysis failed ({type(exc).__name__}). Check captions, credentials and token limits."
                )
