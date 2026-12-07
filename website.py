
import streamlit as st
import json

st.set_page_config(page_title="Wetterbericht")

st.title("🌤️ Mein Wetterbericht")

with open("wetterdaten.json", "r") as datei:
    wetterdaten = json.load(datei)

st.metric("🌡️ Temperatur", f"{wetterdaten['temperatur']} °C")
st.metric("💧 Luftfeuchtigkeit", f"{wetterdaten['luftfeuchtigkeit']} %")
st.metric("🌬️ Luftdruck", f"{wetterdaten['luftdruck']} hPa")
st.metric("🍃 Windgeschwindigkeit", f"{wetterdaten['wind']} km/h")
st.metric("🌧️ Regenmenge", f"{wetterdaten['regen']} mm")
