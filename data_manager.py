import requests
import os
from dotenv import load_dotenv
from requests.auth import HTTPBasicAuth

load_dotenv()

api_url = "https://api.sheety.co/7ba95246e3738896782bd6e1fae81904/flightDealsTracker/prices"
put_url = "https://api.sheety.co/7ba95246e3738896782bd6e1fae81904/flightDealsTracker/prices/"

class DataManager:
    #This class is responsible for talking to the Google Sheet.
    def __init__(self):
        self.user = os.getenv("SHEETY_USERNAME")
        self.password = os.getenv("SHEETY_PASSWORD")
        self.authorization = HTTPBasicAuth(self.user, self.password)
        self.destination_data = {}

    def get_destination_data(self):
        data = requests.get(url=api_url, auth=self.authorization).json()
        self.destination_data = data["prices"]
        return self.destination_data

    def update_destination_codes(self):
        for city in self.destination_data:
            new_data = {
                "price": {
                    "iataCode": city["iataCode"]
                }
            }
            response = requests.put(
                url=f"{put_url}{city['id']}",
                json=new_data,
                auth=self.authorization
            )
            print(response.text)