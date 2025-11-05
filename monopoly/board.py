from monopoly.ai import Ai
from monopoly.data import tiles_data
from monopoly.player import Player

board = f"""
 ________________________________________________________________________________________
|       |       |       |       |       |       |       |       |       |       |       |
|       |       |       |       |       |       |       |       |       |       |       |
|_______|_______|_______|_______|_______|_______|_______|_______|_______|_______|_______|
|       |                                                                       |       |
|       |                                                                       |       |
|_______|                                                                       |_______|
|       |                                                                       |       |
|       |                                                                       |       |
|_______|                                                                       |_______|
|       |                                                                       |       |
|       |                                                                       |       |
|_______|                                                                       |_______|
|       |                                                                       |       |
|       |                                                                       |       |
|_______|                                                                       |_______|
|       |                                                                       |       |
|       |                                                                       |       |
|_______|                                                                       |_______|
|       |                                                                       |       |
|       |                                                                       |       |
|_______|                                                                       |_______|
|       |                                                                       |       |
|       |                                                                       |       |
|_______|                                                                       |_______|
|       |                                                                       |       |
|       |                                                                       |       |
|_______|                                                                       |_______|
|       |                                                                       |       |
|       |                                                                       |       |
|_______|_______________________________________________________________________|_______|
|       |       |       |       |       |       |       |       |       |       |       |
|       |       |       |       |       |       |       |       |       |       |       |
|_______|_______|_______|_______|_______|_______|_______|_______|_______|_______|_______|"""


class Board:
    def __init__(self):
        self.board = [i for i in tiles_data]



    def step(self, cube: int, player: Player | Ai):
        if player.step + cube < 40:
            player.where = self.board[player.step + cube]
            player.place = player.where["name"]
        else:
            player.where = self.board[(player.step + cube) - 40]
            player.step = (player.step + cube) - 40
            player.place = player.where["name"]

    @staticmethod
    def start(cube: int, player: Player | Ai):
        if player.step + cube >= 40:
            player.money += 200

    @staticmethod
    def add_step(cube: int, player: Player | Ai):
        player.step += cube


