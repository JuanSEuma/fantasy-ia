import pandas as pd
import requests


class StatsScraper:
    def __init__(self, url):
        self.url = url

    def scrape(self):
        response = requests.get(self.url)
        return response.textrecuer