import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

class BinanceClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

       

        self.client = Client(api_key, api_secret)

    def place_order(self, **params):
        return self.client.futures_create_order(**params)