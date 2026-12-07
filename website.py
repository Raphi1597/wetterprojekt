
import streamlit as st
import json

st.set_page_config(
    page_title="Mein Wetterbericht",
    page_icon="🌤️",
    layout="wide"
)

st.title("🌤️ Mein Wetterbericht")
st.write("Aktuelle Messwerte meiner Wetterstation")

try:
    with open("wetterdaten.json", "r", encoding="utf-8") as datei:
        wetterdaten = json.load(datei)

    st.metric("Außentemperatur", f"{wetterdaten['aussentemperatur']} °C")
    st.metric("Außen-Luftfeuchtigkeit", f"{wetterdaten['aussen_luftfeuchtigkeit']} %")
    st.metric("Temperatur", f"{wetterdaten['temperatur']} °C")
    st.metric("Luftfeuchtigkeit", f"{wetterdaten['luftfeuchtigkeit']} %")
    st.metric("Luftdruck", f"{wetterdaten['luftdruck']} hPa")
    st.metric("Windgeschwindigkeit", f"{wetterdaten['wind']} km/h")
    st.metric("Regenmenge", f"{wetterdaten['regen']} mm")
    st.metric("Gefühlte Temperatur", f"{wetterdaten['gefuehlte_temperatur']} °C")
    st.metric("Messzeit", f"{wetterdaten['Messzeit']} Uhr")

except FileNotFoundError:
    st.error("Die Datei wetterdaten.json wurde nicht gefunden.")

except (KeyError, json.JSONDecodeError):
    st.error("Die Wetterdaten sind unvollständig oder fehlerhaft.")
