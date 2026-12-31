
import streamlit as st
import requests
from datetime import date, datetime

st.set_page_config(
    page_title="3 Tage Vorhersage",
    page_icon="🌤️",
    layout="wide"
)

st.title("🌤️ 3 Tage Wettervorhersage")
st.write("Die Wettervorhersage für Freistadt und Umgebung.")

URL = "https://api.open-meteo.com/v1/forecast"

PARAMS = {
    "latitude": 48.51,
    "longitude": 14.50,
    "timezone": "Europe/Vienna",
    "forecast_days": 3,
    "daily": (
        "weather_code,"
        "temperature_2m_max,"
        "temperature_2m_min,"
        "precipitation_probability_max,"
        "wind_speed_10m_max"
    )
}

def wetterbeschreibung(code):
    if code == 0:
        return "Klarer Himmel", "☀️"
    elif code in [1, 2]:
        return "Teilweise bewölkt", "🌤️"
    elif code == 3:
        return "Bewölkt", "☁️"
    elif code in [45, 48]:
        return "Nebel", "🌫️"
    elif code in [51, 53, 55, 56, 57]:
        return "Nieselregen", "🌦️"
    elif code in [61, 63, 65, 66, 67]:
        return "Regen", "🌧️"
    elif code in [71, 73, 75, 77]:
        return "Schnee", "❄️"
    elif code in [80, 81, 82]:
        return "Regenschauer", "🌧️"
    elif code in [85, 86]:
        return "Schneeschauer", "🌨️"
    elif code in [95, 96, 99]:
        return "Gewitter", "⛈️"
    return "Unbekannt", "🌡️"

try:
    antwort = requests.get(
        URL,
        params=PARAMS,
        timeout=45
    )
    antwort.raise_for_status()
    daten = antwort.json()["daily"]

    namen = ["Heute", "Morgen", "Übermorgen"]

    for i in range(3):
        datum = date.fromisoformat(daten["time"][i])
        beschreibung, symbol = wetterbeschreibung(
            daten["weather_code"][i]
        )

        st.divider()
        st.header(f"{symbol} {namen[i]} – {datum.strftime('%d.%m.%Y')}")
        st.subheader(beschreibung)

        col1, col2, col3, col4 = st.columns([1, 1, 1.3, 1.5])

        col1.metric(
            "Höchsttemperatur",
            f"{daten['temperature_2m_max'][i]:.1f} °C"
        )
        col2.metric(
            "Tiefsttemperatur",
            f"{daten['temperature_2m_min'][i]:.1f} °C"
        )
        col3.metric(
            "Regenwahrscheinlichkeit",
            f"{daten['precipitation_probability_max'][i]} %"
        )
        col4.metric(
            "Max. Windgeschwindigkeit",
            f"{daten['wind_speed_10m_max'][i]:.1f} km/h"
        )

    st.divider()
    st.caption("Wettervorhersage: Open-Meteo")

except Exception as fehler:
    st.error("Die Wettervorhersage konnte nicht geladen werden.")
    st.caption(str(fehler))
