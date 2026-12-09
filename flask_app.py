# Add to this file for the Microweb app lab
from flask import Flask
from flask import request
from flask import render_template
import datetime
import requests
from geopy.geocoders import Nominatim
import folium

microweb_app = Flask(__name__)

WEATHER_CODES = {
    0: "Helder", 1: "Overwegend helder", 2: "Half bewolkt", 3: "Bewolkt",
    45: "Mist", 48: "Rijpmist",
    51: "Lichte motregen", 53: "Motregen", 55: "Zware motregen",
    61: "Lichte regen", 63: "Regen", 65: "Zware regen",
    71: "Lichte sneeuw", 73: "Sneeuw", 75: "Zware sneeuw",
    80: "Regenbuien", 81: "Regenbuien", 82: "Zware regenbuien",
    95: "Onweer"
}

@microweb_app.route("/")
def main():
    return render_template("index.html", datetime_now = datetime.datetime.now())

@microweb_app.route("/location")
@microweb_app.route("/map")
def location():
    ip_data = requests.get("http://ip-api.com/json/").json()
    default_city = ip_data.get("city", "") + ", " + ip_data.get("country", "")
    city_country = request.args.get("city", default_city)

    geolocator = Nominatim(user_agent="biasc.be")
    loc = geolocator.geocode(city_country)

    if loc is None:
        return "Locatie niet gevonden: " + city_country, 404

    coordinates = [loc.latitude, loc.longitude]

    # Weer ophalen voor deze coördinaten
    weer = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": loc.latitude,
            "longitude": loc.longitude,
            "current_weather": "true"
        },
        timeout=10
    ).json()["current_weather"]
    omschrijving = WEATHER_CODES.get(weer["weathercode"], "Onbekend")

    # Kaart maken (80% van de hoogte, zodat er plaats is voor het weer)
    m = folium.Map(location=coordinates, tiles="OpenStreetMap", zoom_start=12, height="80%")
    folium.Marker(coordinates, popup=loc.address).add_to(m)

    weer_html = (
        '<div style="position:fixed;bottom:0;left:0;width:100%;height:20%;'
        'background:white;font-family:sans-serif;padding:10px;box-sizing:border-box;">'
        "<h3>Weer in " + city_country + "</h3>"
        "<p>" + omschrijving + ", " + str(weer["temperature"]) + " °C, wind "
        + str(weer["windspeed"]) + " km/u</p></div>"
    )

    html = m.get_root().render()
    return html.replace("</body>", weer_html + "</body>")

if __name__ == "__main__":
    microweb_app.run(host="0.0.0.0", port=5555)