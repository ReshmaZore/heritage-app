import streamlit as st
import folium
from streamlit_folium import st_folium

# ---------- PAGE CONFIG (MUST BE FIRST) ----------
st.set_page_config(
    page_title="Maharashtra Heritage",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------- HIDE SIDEBAR ----------
st.markdown("""
<style>
[data-testid="stSidebar"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)

# ---------- LOGIN CHECK ----------
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.switch_page("loginpg.py")

# ---------- PAGE CONTENT ----------
st.title("🏰 Maharashtra Heritage")
st.caption("Forts, monuments and cultural landmarks")

# ---------- MAP ----------
m = folium.Map(
    location=[19.7515, 75.7139],
    zoom_start=6
)

heritage_sites = [
    {"id": "ajanta", "name": "Ajanta Caves", "lat": 20.5519, "lon": 75.7033},
    {"id": "ellora", "name": "Ellora Caves", "lat": 20.0258, "lon": 75.1790},
    {"id": "raigad", "name": "Raigad Fort", "lat": 18.2340, "lon": 73.4470},
    {"id": "gateway", "name": "Gateway of India", "lat": 18.9220, "lon": 72.8347},
]

for site in heritage_sites:
    folium.Marker(
        [site["lat"], site["lon"]],
        popup=f"<b>{site['name']}</b>",
        icon=folium.Icon(color="orange")
    ).add_to(m)

st_folium(m, height=520, width="100%")

# ---------- INFO CARDS ----------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
        <h3>🏺 Cultural Info</h3>
        <p>History, traditions, festivals, food, and cultural identity.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <h3>🧭 Itinerary</h3>
        <p>Day-wise travel plans based on interests and duration.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <style>
    .card {
        padding: 25px;
        border-radius: 15px;
        height: 220px;
        border: 2px solid #FF9933;
        box-shadow: 0 4px 12px rgba(0,0,0,0.4);
        transition: transform 0.2s ease-in-out;
    }
    .card:hover {
        transform: translateY(-5px);
    }
    </style>

    <div class="card">
        <h3>📊 Analysis</h3>
        <p>Tourism trends, visitor data, and heritage insights.</p>
    </div>
    """, unsafe_allow_html=True)



# ---------- BACK NAVIGATION ----------
st.page_link(
    "app.py",
    label="⬅️ Back to India Map"
)
