
import streamlit as st
import json

st.set_page_config(
    page_title="Mein Wetterbericht",
    page_icon="🌤️",
    layout="wide"
)

st.title("Wetter Freistadt")
st.write("Aktuelle Messwerte meiner Wetterstation")
st.write("Die Messdaten der Wetterstation werden in abständen von 10 Minuten aktualisiert")
try:
    with open("wetterdaten.json", "r", encoding="utf-8") as datei:
        wetterdaten = json.load(datei)

    st.metric("Außentemperatur", f"{wetterdaten['aussentemperatur']} °C")
    st.metric("Außen-Luftfeuchtigkeit", f"{wetterdaten['aussen_luftfeuchtigkeit']} %")
    st.metric("Luftdruck", f"{wetterdaten['luftdruck']} hPa")
    st.metric("Windgeschwindigkeit", f"{wetterdaten['wind']} km/h")
    st.metric("Regen letzte Stunde", f"{wetterdaten['regen_1h']} mm")
    st.metric("Regen letzte 24 Stunden", f"{wetterdaten['regen_24h']} mm")
    st.metric("Gefühlte Temperatur", f"{wetterdaten['gefuehlte_temperatur']} °C")

except FileNotFoundError:
    st.error("Die Datei wetterdaten.json wurde nicht gefunden.")

except (KeyError, json.JSONDecodeError):
    st.error("Die Wetterdaten sind unvollständig oder fehlerhaft.")
