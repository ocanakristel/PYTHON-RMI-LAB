import Pyro5.api


def main():
    try:
        # Locate the remote registry
        ns = Pyro5.api.locate_ns(host="127.0.0.1", port=9000)

        
        with Pyro5.api.Proxy(ns.lookup("laptop")) as laptop:
            print(f"Name: {laptop.getName()}")
            print(f"Description: {laptop.getDescription()}")
            print(f"Price: {laptop.getPrice()}")
    except Exception as e:
        print("Client error occurred", e)


if __name__ == "__main__":
    main()
