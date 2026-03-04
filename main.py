import json
import time
from steam_api import get_steam_deals
from notifier import show_popup

with open("config.json") as f:
    config = json.load(f)

min_discount = config["min_discount"]
interval = config["check_interval_minutes"] * 60

print("Seam Deal Notifier Iniciado!") 

while True:
    deals = get_steam_deals()
    
    for deal in deals:
        if deal["discount"]>= min_discount:
            show_popup(deal)
            
            time.sleep(interval)
            