import os
import json
import base64
import urllib.request
import urllib.error
from nacl.public import PublicKey, SealedBox
import urllib.parse

OWNER = "Raphi1597"
REPO = "wetterprojekt"

client_id = os.environ["NETATMO_CLIENT_ID"]
client_secret = os.environ["NETATMO_CLIENT_SECRET"]
refresh_token = os.environ["NETATMO_REFRESH_TOKEN"]
github_token = os.environ["GH_Secrets_token"]

def api_request(url, method="GET", data=None, token=None):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "Wetterprojekt"
    }

    if token:
        headers["Authorization"] = f"Bearer {token}"

    if data is not None:
        headers["Content-Type"] = "application/json"

    request = urllib.request.Request(
        url,
        data=json.dumps(data).encode("utf-8") if data is not None else None,
        headers=headers,
        method=method
    )

    with urllib.request.urlopen(request) as response:
        content = response.read()
        return json.loads(content) if content else {}

def netatmo_request(data):
    request = urllib.request.Request(
        "https://api.netatmo.com/oauth2/token",
        data=urllib.parse.urlencode(data).encode("utf-8"),
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST"
    )

    with urllib.request.urlopen(request) as response:
        return json.loads(response.read())

tokens = netatmo_request({
    "grant_type": "refresh_token",
    "refresh_token": refresh_token,
    "client_id": client_id,
    "client_secret": client_secret
})

access_token = tokens["access_token"]
new_refresh_token = tokens["refresh_token"]

base_url = f"https://api.github.com/repos/{OWNER}/{REPO}"
headers_token = github_token

public_key = api_request(
    f"{base_url}/actions/secrets/public-key",
    token=headers_token
)

key = PublicKey(base64.b64decode(public_key["key"]))
sealed_box = SealedBox(key)
encrypted = sealed_box.encrypt(new_refresh_token.encode("utf-8"))

api_request(
    f"{base_url}/actions/secrets/NETATMO_REFRESH_TOKEN",
    method="PUT",
    data={
        "encrypted_value": base64.b64encode(encrypted).decode("utf-8"),
        "key_id": public_key["key_id"]
    },
    token=headers_token
)

stationen = api_request(
    "https://api.netatmo.com/api/getstationsdata",
    token=access_token
)

geraet = stationen["body"]["devices"][0]
module = geraet.get("modules", [])

aussen = next(m for m in module if m.get("type") == "NAModule1")
windmesser = next(m for m in module if m.get("type") == "NAModule2")
regenmesser = next(m for m in module if m.get("type") == "NAModule3")

temperatur = aussen["dashboard_data"]["Temperature"]
feuchtigkeit = aussen["dashboard_data"]["Humidity"]
luftdruck = geraet["dashboard_data"]["Pressure"]
wind = windmesser["dashboard_data"]["WindStrength"] * 3.6
regen_1h = regenmesser["dashboard_data"]["sum_rain_1"]
regen_24h = regenmesser["dashboard_data"]["sum_rain_24"]

gefuehlte_temperatur = temperatur

if temperatur <= 10 and wind > 4.8:
    gefuehlte_temperatur = (
        13.12
        + 0.6215 * temperatur
        - 11.37 * wind ** 0.16
        + 0.3965 * temperatur * wind ** 0.16
    )

wetterdaten = {
    "aussentemperatur": round(temperatur, 1),
    "aussen_luftfeuchtigkeit": feuchtigkeit,
    "luftdruck": round(luftdruck, 1),
    "regen_1h": round(regen_1h, 1),
    "regen_24h": round(regen_24h, 1),
    "wind": round(wind, 1),
    "gefuehlte_temperatur": round(gefuehlte_temperatur, 1)
}

inhalt = base64.b64encode(
    json.dumps(wetterdaten, ensure_ascii=False, indent=4).encode("utf-8")
).decode("utf-8")

datei = api_request(
    f"{base_url}/contents/wetterdaten.json",
    token=headers_token
)

api_request(
    f"{base_url}/contents/wetterdaten.json",
    method="PUT",
    data={
        "message": "Wetterdaten automatisch aktualisiert",
        "content": inhalt,
        "sha": datei["sha"],
        "branch": "main"
    },
    token=headers_token
)

print("Wetterdaten erfolgreich aktualisiert!")
