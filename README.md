# Python RMI Lab (Pyro5)

A Python translation of a Java RMI product example.

| Python | Java |
|---|---|
| `product.py` | `Product.java` |
| `server.py` | `ProductImpl.java`, `Server.java` |
| `client.py` | `Client.java` |
| Pyro5 name server | `rmiregistry` |

## Requirements
Python 3 and Pyro5:

    pip install Pyro5

## How to run
Open three terminals in this folder and run these in order.

1. Name server (keep it open):

       python -m Pyro5.nameserver -n 127.0.0.1 -p 9000

2. Server (keep it open):

       python server.py

3. Client:

       python client.py

`ServerImpl.java` is empty in the original project, so it has nothing to translate.
