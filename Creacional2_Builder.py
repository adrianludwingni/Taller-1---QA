class Computadora:
    def __init__(self):
        self.procesador = None
        self.ram = None
        self.disco = None
        self.tarjeta_grafica = None

    def __str__(self):
        return (
            f"Computadora con procesador {self.procesador}, "
            f"RAM {self.ram}, disco {self.disco} "
            f"y tarjeta gráfica {self.tarjeta_grafica}"
        )


class ConstructorComputadora:
    def __init__(self):
        self.computadora = Computadora()

    def agregar_procesador(self, procesador):
        self.computadora.procesador = procesador
        return self

    def agregar_ram(self, ram):
        self.computadora.ram = ram
        return self

    def agregar_disco(self, disco):
        self.computadora.disco = disco
        return self

    def agregar_tarjeta_grafica(self, tarjeta_grafica):
        self.computadora.tarjeta_grafica = tarjeta_grafica
        return self

    def obtener_computadora(self):
        return self.computadora


# Uso del patron
constructor = ConstructorComputadora()

computadora_gamer = (
    constructor
    .agregar_procesador("Intel Core i7")
    .agregar_ram("16 GB")
    .agregar_disco("500 GB SSD")
    .agregar_tarjeta_grafica("NVIDIA RTX 4050")
    .obtener_computadora()
)

print(computadora_gamer)