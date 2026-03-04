from notifier import show_popup, app
from steam_api import get_steam_deals
import json

shown_deals = set()
deal_queue = []

with open("config.json") as f:
    config = json.load(f)

MIN_DISCOUNT = config["min_discount"]
INTERVAL = config["check_interval_minutes"] * 60
SHOW_DELAY = 12000 

print("Steam Deal Notifier Iniciado!")


def show_next_deal():
    global deal_queue

    if deal_queue:
        deal = deal_queue.pop(0)
        show_popup(deal)
        app.after(SHOW_DELAY, show_next_deal)


def check_deals():
    global deal_queue, shown_deals

    deals = get_steam_deals()
    filtered = []

    for d in deals:
        if d.get("discount", 0) >= MIN_DISCOUNT:
            if d.get("id") not in shown_deals:
                filtered.append(d)
                shown_deals.add(d.get("id"))

    deal_queue = filtered.copy()

    if deal_queue:
        show_next_deal()

    app.after(INTERVAL * 1000, check_deals)


check_deals()
app.mainloop()
