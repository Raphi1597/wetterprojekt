
import streamlit as st
import requests

st.set_page_config(
    page_title="Wetter Freistadt",
    page_icon="🌤️",
    layout="wide"
)

st.title("Wetter Freistadt")
st.write("Willkommen bei deinem aktuellen Wetterbericht aus Freistadt!")

url = "https://raw.githubusercontent.com/Raphi1597/wetterprojekt/main/wetterdaten.json"

try:
    antwort = requests.get(
    f"{url}?t={__import__('time').time()}",
    timeout=15
)
    antwort.raise_for_status()
    wetterdaten = antwort.json()

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Temperatur", f"{wetterdaten['aussentemperatur']} °C")

    with col2:
        st.metric("Windgeschwindigkeit", f"{wetterdaten['wind']} km/h")

except Exception as fehler:
    st.error("Die Wetterdaten konnten gerade nicht geladen werden.")
    st.caption(str(fehler))

