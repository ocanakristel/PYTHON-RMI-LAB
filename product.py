from abc import ABC, abstractmethod


class Product(ABC):
    @abstractmethod
    def getName(self): ...

    @abstractmethod
    def getDescription(self): ...

    @abstractmethod
    def getPrice(self): ...
