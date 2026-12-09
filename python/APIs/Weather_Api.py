from whatsapp import send_message

api_key="3b7e146673c5c38a2a4889ccdd75cd80"
lat=33.686733838728045
lon=73.11755278630663
api_endpoint="https://api.openweathermap.org/data/2.5/forecast"
import requests

api_params={
    "lat":lat,
    "lon":lon,
    "appid":api_key,
    "cnt":4

}
response= requests.get(api_endpoint,params=api_params)
weather_data= response.json()

will_rain=False
for hour_data in weather_data["list"]:
    condition_code= hour_data["weather"][0]["id"]
    if int(condition_code) < 700:
        will_rain=True
if will_rain:
    print("bring an umbrella with you else ")
    send_message("bring an umbrella with you Muaaz")
else:
    print("dont bring the umbrella today the weather seems fine")
    send_message("Muaaz kia haal hee jani ")


