import streamlit as st
import folium
from streamlit_folium import st_folium

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Indian Heritage Sites",
    layout="wide"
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
    st.switch_page("pages/loginpg.py")

# ---------- TITLE ----------
st.title("🇮🇳 Heritage of India")
st.caption("Click on a state to explore heritage places")

# ---------- MAP ----------
m = folium.Map(location=[22.5, 78.9], zoom_start=5)

folium.Marker(
    location=[19.7515, 75.7139],
    tooltip="Maharashtra Heritage",
    icon=folium.Icon(color="orange", icon="info-sign")
).add_to(m)

# ---------- RENDER MAP & CAPTURE EVENT ----------
map_data = st_folium(m, height=650, width="100%")

# ---------- CLICK DETECTION ----------
if map_data and map_data.get("last_object_clicked"):
    lat = map_data["last_object_clicked"]["lat"]
    lon = map_data["last_object_clicked"]["lng"]

    # Maharashtra coordinates match
    if 18 <= lat <= 22 and 72 <= lon <= 78:
        st.switch_page("pages/maharashtra.py")
