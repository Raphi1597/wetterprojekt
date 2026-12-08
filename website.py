
import streamlit as st
import json

st.set_page_config(
    page_title="Mein Wetterbericht",
    page_icon="🌤️",
    layout="wide"
)

st.title("Wetter Freistadt")
st.write("Die Messdaten der Wetterstation werden in Abständen von ca 1 Stunde aktualisiert")
try:
    with open("wetterdaten.json", "r", encoding="utf-8") as datei:
        wetterdaten = json.load(datei)

    st.subheader("Aktuelles Wetter")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Temperatur",
        f"{wetterdaten['aussentemperatur']} °C"
    )

with col2:
    st.metric(
        "Windgeschwindigkeit",
        f"{wetterdaten['wind']} km/h"
    )

    st.metric("Außentemperatur", f"{wetterdaten['aussentemperatur']} °C")
    st.metric("Außen-Luftfeuchtigkeit", f"{wetterdaten['aussen_luftfeuchtigkeit']} %")
    st.metric("Luftdruck", f"{wetterdaten['luftdruck']} hPa")
    st.metric("Windgeschwindigkeit", f"{wetterdaten['wind']} km/h")
    st.write("Regen letzte Stunde:")
    st.write("Diese Funktion ist im Winter nicht verfügbar")
    st.write("Regen letzte 24 Stunden")
    st.write("Diese Funktion ist im Winter nicht verfügbar")
    st.metric("Gefühlte Temperatur", f"{wetterdaten['gefuehlte_temperatur']} °C")

except FileNotFoundError:
    st.error("Die Datei wetterdaten.json wurde nicht gefunden.")

except (KeyError, json.JSONDecodeError):
    st.error("Die Wetterdaten sind unvollständig oder fehlerhaft.")
