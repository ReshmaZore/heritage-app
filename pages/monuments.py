import streamlit as st

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.switch_page("pages/loginpg.py")

# HIDE SIDEBAR COMPLETELY
st.markdown("""
<style>
[data-testid="stSidebar"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)      

st.title("🏛 Monuments in Maharashtra") 

st.set_page_config(layout="wide")

# Read URL parameter
params = st.experimental_get_query_params()
monument_id = params.get("id", [""])[0]

data = {
    "ajanta": {
        "name": "Ajanta Caves",
        "image": "https://upload.wikimedia.org/wikipedia/commons/3/3c/Ajanta_Caves.jpg",
        "info": "Ajanta Caves are Buddhist rock-cut caves famous for ancient murals."
    },
    "ellora": {
        "name": "Ellora Caves",
        "image": "https://upload.wikimedia.org/wikipedia/commons/6/6a/Ellora_Caves%2C_India.jpg",
        "info": "Ellora Caves represent Hindu, Buddhist and Jain traditions."
    },
    "raigad": {
        "name": "Raigad Fort",
        "image": "https://upload.wikimedia.org/wikipedia/commons/6/6f/Raigad_Fort.jpg",
        "info": "Raigad Fort was the capital of Chhatrapati Shivaji Maharaj."
    },
    "gateway": {
        "name": "Gateway of India",
        "image": "https://upload.wikimedia.org/wikipedia/commons/0/0c/Gateway_of_India_Mumbai.jpg",
        "info": "Gateway of India is a historic monument in Mumbai built in 1924."
    }
}

monument = data.get(monument_id)

if monument:
    st.title(f"🏛️ {monument['name']}")
    col1, col2 = st.columns([1, 1])

    with col1:
        st.image(monument["image"], use_column_width=True)

    with col2:
        st.markdown(monument["info"])
else:
    st.error("Monument not found")
