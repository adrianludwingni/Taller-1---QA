from abc import ABC, abstractmethod


class Documento(ABC):
    @abstractmethod
    def ver(self):
        pass


class DocumentoReal(Documento):
    def __init__(self, nombre):
        self.nombre = nombre

    def ver(self):
        print(f"Mostrando el documento: {self.nombre}")


class ProxyDocumento(Documento):
    def __init__(self, nombre, usuario):
        self.nombre = nombre
        self.usuario = usuario
        self.documento_real = None

    def ver(self):
        if self.usuario == "gerente":
            if self.documento_real is None:
                self.documento_real = DocumentoReal(self.nombre)
            self.documento_real.ver()
        else:
            print(f"Acceso denegado al documento {self.nombre} para el usuario {self.usuario}")


# Uso del patron
documento1 = ProxyDocumento("Informe_financiero.pdf", "gerente")
documento1.ver()

documento2 = ProxyDocumento("Informe_financiero.pdf", "empleado")
documento2.ver()