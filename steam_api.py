import requests

Steam_Api = "https://store.steampowered.com/api/featuredcategories/"


#Con esta funcion se obtienen las ofertes desde la api de steam
#tomara todas aquellas que contengan porcentaje de descuento

def get_stema_deals():
    try:
        response = requests.get(Steam_Api)
        data = response.json()
        
        specials = data ["specials"]["items"]
        deals = []
        
        for item in specials:
            deals.append({
                "name": item["name"],
                "discounts":item["discount_percent"],
                "price": item["final_price"]/100,
                "original": item["original_price"]/100
            })
            
            return deals
    except: return [] 