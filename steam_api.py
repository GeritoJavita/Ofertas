import requests

Steam_Api = "https://store.steampowered.com/api/featuredcategories/?cc=co&l=spanish"


#Con esta funcion se obtienen las ofertes desde la api de steam
#tomara todas aquellas que contengan porcentaje de descuento

def get_steam_deals():
    try:
        response = requests.get(Steam_Api)
        data = response.json()

        specials = data.get("specials", {}).get("items", [])
        deals = []

        for item in specials:
            discount = item.get("discount_percent", 0)

            # Solo agregar si realmente tiene descuento
            if discount > 0:
                deals.append({
                    "id": item.get("id"),
                "name": item.get("name", "Unknown"),
                "discount": discount,
                "price": item.get("final_price", 0) / 100,
                "original": item.get("original_price", 0) / 100
})


        return deals

    except Exception as e:
        print("Error en Steam API:", e)
        return []