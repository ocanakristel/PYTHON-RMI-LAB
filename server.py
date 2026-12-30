"""Equivalent to ProductImpl.java and Server.java."""
import Pyro5.api

from product import Product


@Pyro5.api.expose  # makes the methods callable remotely
class ProductImpl(Product):
    def __init__(self, name, description, price):
        self._name = name
        self._description = description
        self._price = price

    def getName(self):
        return self._name

    def getDescription(self):
        return self._description

    def getPrice(self):
        return self._price


def main():
    print("Server is booting up..")

    products = {
        "laptop": ProductImpl("Laptop", "Lenovo laptop", 800000.0),
        "ram": ProductImpl("Mobile", "MI 9 mobile", 24000.0),
        "bag": ProductImpl("Bag", "Branded bag", 800.0),
        "charger": ProductImpl("Charger", "MI Charger", 230.0),
    }

    try:
        with Pyro5.api.Daemon(host="127.0.0.1") as daemon:
            # The name server plays the role of rmiregistry
            ns = Pyro5.api.locate_ns(host="127.0.0.1", port=9000)

            for key, product in products.items():
                uri = daemon.register(product)  # like exportObject()
                ns.register(key, uri)           # like registry.bind()
                print(f"Registered '{key}' -> {product.getName()}")

            print("Server is ready. Press Ctrl+C to stop.")
            daemon.requestLoop()
    except Exception as e:
        print("Some server error", e)


if __name__ == "__main__":
    main()
