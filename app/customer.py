import datetime
import math
from app.shop import Shop


class Customer:
    def __init__(
        self, name: str, product_cart: dict, location: list, money: int, car: dict
    ) -> None:
        self.name = name
        self.product_cart = product_cart
        self.location = location
        self.money = money
        self.car = car

    def calculate_trip_cost(self, shop: Shop, fuel_price: float) -> float:
        distance = (
            math.sqrt(
                (shop.location[0] - self.location[0]) ** 2
                + (shop.location[1] - self.location[1]) ** 2
            )
            * 2
        )
        liters = distance / 100 * self.car["fuel_consumption"]
        fuel_cost = fuel_price * liters
        product_cost = (
            (self.product_cart["milk"] * shop.products["milk"])
            + (self.product_cart["bread"] * shop.products["bread"])
            + (self.product_cart["butter"] * shop.products["butter"])
        )
        trip_cost = product_cost + fuel_cost
        return trip_cost

    def visit_shop(self, shop: Shop, cost: float) -> None:
        print()
        print(datetime.datetime.now().strftime("Date: %d/%m/%Y %H:%M:%S"))
        print(f"Thanks, {self.name}, for your purchase!")
        print("You have bought:")
        price = {
            product: shop.products[product] * self.product_cart[product]
            for product in self.product_cart
        }
        for (v1, v2), d1 in zip(self.product_cart.items(), price.values()):
            if isinstance(d1, int) or (isinstance(d1, float) and d1.is_integer()):
                d_str = str(int(d1))
            else:
                d_str = str(d1)
            print(f"{v2} {v1}s for {d_str} dollars")

        total_cost = sum(price.values())
        print(f"Total cost is {total_cost} dollars")
        print("See you again!")
        print()
        print(f"{self.name} rides home")
        print(f"{self.name} now has {self.money - cost:.2f} dollars")
        print()

    @staticmethod
    def choose_cheapest_trip(
        customers: list, shops: list[Shop], fuel_price: float
    ) -> None:
        for customer in customers:
            print(f"{customer.name} has {customer.money} dollars")
            best_shop_list = {}
            for shop in shops:
                trip_cost = customer.calculate_trip_cost(shop, fuel_price)
                print(
                    f"{customer.name}'s trip to the {shop.name} costs {trip_cost:.2f}"
                )
                if customer.money >= trip_cost:
                    best_shop_list[trip_cost] = shop
            if best_shop_list:
                cost = min(best_shop_list.keys())
                best_shop = best_shop_list[cost]
                print(f"{customer.name} rides to {best_shop.name}")
                customer.visit_shop(best_shop, cost)
            else:
                print(
                    f"{customer.name} doesn't have enough money to make a purchase in any shop"
                )
