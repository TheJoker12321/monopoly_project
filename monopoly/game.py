from monopoly.ai import Ai
from monopoly.board import Board
from monopoly.cube import Cube
from monopoly.player import Player


class Game:
    def __init__(self):
        self.board = Board()
        self.player = Player("idan", self.board)
        self.ai = Ai()

    def play(self):
        count = 20
        while count:
            print("turn the player: ")
            cube = Cube().cube
            self.board.step(cube, self.player)
            self.board.start(cube, self.player)
            self.board.add_step(cube, self.player)
            ask_player = self.player.ask_if_buy()
            if ask_player == "N":
                pass
            else:
                pass
