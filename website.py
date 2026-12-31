
import streamlit as st
import requests
import json
from datetime import datetime
from zoneinfo import ZoneInfo
from collections import Counter

st.set_page_config(
    page_title="Wetter Freistadt",
    page_icon="🌤️",
    layout="wide"
)

st.title("🌤️ Wetter Freistadt")
st.subheader("Wettervorhersage für heute")

# Aktuelle Messwerte von deiner Netatmo-Station
NETATMO_URL = (
    "https://raw.githubusercontent.com/"
    "Raphi1597/wetterprojekt/main/wetterdaten.json"
)

# Open-Meteo Vorhersage
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

PARAMS = {
    "latitude": 48.51,
    "longitude": 14.50,
    "timezone": "Europe/Vienna",
    "forecast_days": 1,
    "daily": [
        "weather_code",
        "temperature_2m_max",
        "temperature_2m_min",
        "precipitation_probability_max",
        "sunrise",
        "sunset"
    ],
    "hourly": [
        "temperature_2m",
        "precipitation_probability",
        "weather_code"
    ]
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
    # Netatmo-Daten laden
    wetter_antwort = requests.get(
        NETATMO_URL,
        params={"t": datetime.now().timestamp()},
        timeout=15
    )
    wetter_antwort.raise_for_status()
    wetterdaten = wetter_antwort.json()

    st.header("🌡️ Aktuelles Wetter")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Aktuelle Außentemperatur",
            f"{wetterdaten['aussentemperatur']} °C"
        )

    with col2:
        st.metric(
            "Aktuelle Windgeschwindigkeit",
            f"{wetterdaten['wind']} km/h"
        )

    st.divider()

    # Vorhersage laden
    antwort = requests.get(
        FORECAST_URL,
        params=PARAMS,
        timeout=15
    )
    antwort.raise_for_status()
    daten = antwort.json()

    heute = daten["daily"]
    stunden = daten["hourly"]

    jetzt = datetime.now(ZoneInfo("Europe/Vienna"))
    heute_datum = jetzt.date()

    stunden_heute = []

    for i, zeit in enumerate(stunden["time"]):
        zeitpunkt = datetime.fromisoformat(zeit)

        # Beide Zeitwerte ohne Zeitzoneninfo vergleichen:
        zeitpunkt = zeitpunkt.replace(tzinfo=None)
        jetzt_vergleich = jetzt.replace(tzinfo=None, minute=0, second=0, microsecond=0)

        if zeitpunkt.date() == heute_datum and zeitpunkt >= jetzt_vergleich:
            stunden_heute.append({
                "zeit": zeitpunkt.strftime("%H:%M"),
                "temperatur": stunden["temperature_2m"][i],
                "regen": stunden["precipitation_probability"][i],
                "code": stunden["weather_code"][i]
            })

    max_temp = heute["temperature_2m_max"][0]
    min_temp = heute["temperature_2m_min"][0]
    regen_max = heute["precipitation_probability_max"][0]

    beschreibung, symbol = wetterbeschreibung(
        heute["weather_code"][0]
    )

    st.divider()
    st.header("🌤️ Heutige Wettervorhersage")
    st.subheader(f"{symbol} {beschreibung}")

    col1, col2, col3 = st.columns(3)

    col1.metric("Höchsttemperatur", f"{max_temp:.1f} °C")
    col2.metric("Tiefsttemperatur", f"{min_temp:.1f} °C")
    col3.metric("Max. Regenwahrscheinlichkeit", f"{regen_max} %")

    col1, col2 = st.columns(2)

    with col1:
        st.info("🌅 Sonnenaufgang: " + heute["sunrise"][0].split("T")[1])

    with col2:
        st.info("🌇 Sonnenuntergang: " + heute["sunset"][0].split("T")[1])

    st.divider()
    st.header("🌦️ Der Tag im Überblick")

    abschnitte = [
        ("Morgen", 6, 10),
        ("Mittag", 11, 13),
        ("Nachmittag", 14, 17),
        ("Abend", 18, 22)
    ]

    spalten = st.columns(4)

    for spalte, (name, start, ende) in zip(spalten, abschnitte):
        werte = [
            x for x in stunden_heute
            if start <= int(x["zeit"][:2]) <= ende
        ]

        with spalte:
            st.subheader(name)

            if werte:
                temp = sum(x["temperatur"] for x in werte) / len(werte)
                regen = max(x["regen"] for x in werte)

                codes = Counter(x["code"] for x in werte)
                code = codes.most_common(1)[0][0]
                text, icon = wetterbeschreibung(code)

                st.markdown(f"### {icon}")
                st.metric("Temperatur", f"{temp:.1f} °C")
                st.metric("Regen", f"{regen} %")
                st.caption(text)
            else:
                st.caption("Keine Daten verfügbar")

    st.divider()
    st.header("🕒 Stündliche Wettervorhersage")

    if stunden_heute:
        tabellen_daten = []

        for eintrag in stunden_heute:
            text, icon = wetterbeschreibung(eintrag["code"])

            tabellen_daten.append({
                "Uhrzeit": eintrag["zeit"],
                "Wetter": f"{icon} {text}",
                "Temperatur": f"{eintrag['temperatur']:.1f} °C",
                "Regenwahrscheinlichkeit": f"{eintrag['regen']} %"
            })

        st.dataframe(
            tabellen_daten,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("Keine weiteren Stundenwerte für heute verfügbar.")

    st.caption("Vorhersage: Open-Meteo | Aktuelle Messwerte: Netatmo")

except Exception as fehler:
    st.error("Die Wetterdaten konnten nicht geladen werden.")
    st.caption(str(fehler))
