import requests
import os
from twilio.rest import Client
api_key = os.environ.get("OWM_API_KEY")
account_sid = os.environ.get("ACCOUNT_SID")
auth_token =  os.environ.get("AUTH_TOKEN")

API_ENDPOINT = "https://api.openweathermap.org/data/2.5/forecast"
weather_params = {
    "lat":-6.175110,
    "lon":106.865036,
    "cnt": 4,
    "appid": api_key
}

Api_reqw = requests.get(API_ENDPOINT, params=weather_params)
Api_reqw.raise_for_status()
# print(Api_reqw.status_code)


will_rain = False
data = Api_reqw.json()
for i in data["list"]:
    weather_id = i['weather'][0]['id']
    if weather_id < 700:
        will_rain = True
       

if will_rain:
    client = Client(account_sid, auth_token )
    message = client.messages \
        .create(
            
            body="BRING AN UMBRELLA",
            from_= "whatsapp:+14155238886",
            to="whatsapp:+639194021254"    
        )

    print(message.status)