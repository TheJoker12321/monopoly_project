from monopoly.tiles.tiles import Tile


class BonusTile(Tile):
    def __init__(self, tiles):
        super().__init__(tiles)
        self.bonus = tiles["amount"]
        self.start = 200

    def add_bonus(self, money):
        money += self.bonus

    def add_bonus_start(self, money):
        money += self.start