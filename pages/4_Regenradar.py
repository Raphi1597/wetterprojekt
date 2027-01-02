
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Regenvorhersage Freistadt",
    page_icon="🌧️",
    layout="wide"
)

st.title("🌧️ Regenvorhersage")
st.write(
    "Entdecke die Niederschlagsentwicklung für Freistadt, "
    "Oberösterreich und ganz Österreich."
)

st.info(
    "Du kannst die Karte zoomen, verschieben und "
    "verschiedene Regionen auswählen."
)

karten_url = "https://portale.geosphere.at/hpAT/?p=HP_RR_AT"

components.iframe(
    karten_url,
    height=850,
    scrolling=True
)

st.caption(
    "Daten und Karte: GeoSphere Austria"
)

st.link_button(
    "Karte direkt bei GeoSphere Austria öffnen",
    karten_url,
    use_container_width=True
)

