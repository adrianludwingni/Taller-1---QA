from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, order):
        pass

class Order:
    def __init__(self, order_id):
        self.order_id = order_id
        self.status = "Recibido"
        self.observers = []

    def add_observer(self, observer):
        self.observers.append(observer)

    def notify_observers(self):
        for observer in self.observers:
            observer.update(self)

    def set_status(self, status):
        self.status = status
        print(f"\nEl pedido {self.order_id} cambio a estado: {self.status}")
        self.notify_observers()


class Customer(Observer):
    def __init__(self, name):
        self.name = name

    def update(self, order):
        print(f"Cliente {self.name}: su pedido {order.order_id} ahora esta '{order.status}'")


class Kitchen(Observer):
    def update(self, order):
        print(f"Cocina: el pedido {order.order_id} esta ahora en estado '{order.status}'")


class DeliveryPerson(Observer):
    def __init__(self, name):
        self.name = name

    def update(self, order):
        print(f"Repartidor {self.name}: el pedido {order.order_id} esta '{order.status}'")


# Uso del patron
order1 = Order(101)

customer1 = Customer("Adrian")
kitchen = Kitchen()
delivery1 = DeliveryPerson("Erick")

order1.add_observer(customer1)
order1.add_observer(kitchen)
order1.add_observer(delivery1)

order1.set_status("En preparacion")
order1.set_status("Listo para entrega")
order1.set_status("En camino")
order1.set_status("Entregado")