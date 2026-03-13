from abc import ABC, abstractmethod


class Command(ABC):
    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def undo(self):
        pass


class MusicPlayer:
    def play(self):
        print("La musica se esta reproduciendo")

    def pause(self):
        print("La musica esta en pausa")


class PlayCommand(Command):
    def __init__(self, player):
        self.player = player

    def execute(self):
        self.player.play()

    def undo(self):
        self.player.pause()


class PauseCommand(Command):
    def __init__(self, player):
        self.player = player

    def execute(self):
        self.player.pause()

    def undo(self):
        self.player.play()


class RemoteControl:
    def __init__(self):
        self.history = []

    def submit(self, command):
        command.execute()
        self.history.append(command)

    def undo_last(self):
        if self.history:
            print("Deshaciendo ultima accion:")
            self.history.pop().undo()
        else:
            print("No hay acciones para deshacer")


# Uso del patron
player = MusicPlayer()
control = RemoteControl()

control.submit(PlayCommand(player))
control.submit(PauseCommand(player))

control.undo_last()
control.undo_last()
control.undo_last()
