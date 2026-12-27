import streamlit as st

from logic import build, load, recommend

st.set_page_config(page_title="CineMatch", page_icon="🎬")
st.title("🎬 CineMatch")


@st.cache_resource(show_spinner="Downloading MovieLens...")
def get_data():
    return build(*load())


try:
    movies, genre, taste = get_data()
except Exception:
    st.error("Could not download the dataset. Reload the page to try again.")
    st.stop()
title = st.selectbox("A film you like", sorted(movies.title), index=None)
weight = st.slider("Genre match to audience taste", 0.0, 1.0, 0.6)
if title:
    for r in recommend(movies, genre, taste, title, weight).to_dict("records"):
        with st.container(border=True):
            st.subheader(r["title"])
            st.write(r["genres"].replace("|", ", "))
            st.caption(f"Genre similarity {r['genre']:.0%}, rating similarity {r['ratings']:.2f}")
