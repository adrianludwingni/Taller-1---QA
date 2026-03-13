from abc import ABC, abstractmethod


class Bebida(ABC):
    @abstractmethod
    def descripcion(self):
        pass

    @abstractmethod
    def costo(self):
        pass


class CafeSimple(Bebida):
    def descripcion(self):
        return "Cafe simple"

    def costo(self):
        return 2.00


class DecoradorBebida(Bebida):
    def __init__(self, bebida):
        self.bebida = bebida


class ConLeche(DecoradorBebida):
    def descripcion(self):
        return self.bebida.descripcion() + " con leche"

    def costo(self):
        return self.bebida.costo() + 0.50


class ConChocolate(DecoradorBebida):
    def descripcion(self):
        return self.bebida.descripcion() + " y con chocolate"

    def costo(self):
        return self.bebida.costo() + 0.75


# Uso del patron
bebida1 = CafeSimple()
print(bebida1.descripcion(), "- $", bebida1.costo())

bebida2 = ConLeche(CafeSimple())
print(bebida2.descripcion(), "- $", bebida2.costo())

bebida3 = ConChocolate(ConLeche(CafeSimple()))
print(bebida3.descripcion(), "- $", bebida3.costo())