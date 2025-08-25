import json
import os
from app.shop import Shop
from app.customer import Customer


def shop_trip() -> None:
    base_dir = os.path.dirname(__file__)
    config_path = os.path.join(base_dir, "config.json")

    with open(config_path) as f:
        data = json.load(f)

    fuel_price = data["FUEL_PRICE"]
    customers = [
        Customer(i["name"], i["product_cart"], i["location"], i["money"], i["car"])
        for i in data["customers"]
    ]
    shops = [
        Shop(
            i["name"],
            i["location"],
            i["products"],
        )
        for i in data["shops"]
    ]
    Customer.choose_cheapest_trip(customers, shops, fuel_price)
