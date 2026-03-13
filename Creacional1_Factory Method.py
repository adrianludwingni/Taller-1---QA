from abc import ABC, abstractmethod


class Notificacion(ABC):
    @abstractmethod
    def enviar(self, mensaje):
        pass


class NotificacionCorreo(Notificacion):
    def enviar(self, mensaje):
        print(f"Enviando correo electronico: {mensaje}")


class NotificacionSMS(Notificacion):
    def enviar(self, mensaje):
        print(f"Enviando SMS: {mensaje}")


class FabricaNotificaciones:
    @staticmethod
    def crear_notificacion(tipo):
        if tipo == "correo":
            return NotificacionCorreo()
        elif tipo == "sms":
            return NotificacionSMS()
        else:
            raise ValueError("Tipo de notificacion no valida")


# Uso del patron
notificacion1 = FabricaNotificaciones.crear_notificacion("correo")
notificacion1.enviar("Su pedido ha sido confirmado")

notificacion2 = FabricaNotificaciones.crear_notificacion("sms")
notificacion2.enviar("Su codigo de verificacion es 1234")