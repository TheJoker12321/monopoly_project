from monopoly.ai import Ai
from monopoly.board import Board


class Player:
    def __init__(self, name, board: Board):
        self.step = 0
        self.where = board.board[self.step]
        self.money = 1500
        self.name = name
        self.place = ""
        self.assets = []

    def pay_player(self, ai: Ai, amount):
        self.money -= amount
        ai.money += amount

    def buy_asset(self):
        if self.where["price"] < self.money:
            self.assets.append(self.place)
            self.money -= self.where["price"]
        else:
            print("you have no money")

    def ask_if_buy(self):
        ask = input(f"do you want to buy? you have {self.money} $: ")
        while ask != "Y" and ask != "N":
            ask = input(f"do you want to buy? you have {self.money} $: ")
        return ask
