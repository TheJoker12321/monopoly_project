from monopoly.tiles.tiles import Tile


class TaxTile(Tile):
    def __init__(self, tiles):
        super().__init__(tiles)
        self.tax = tiles["amount"]

    def tax_rate(self, money):
        money -= self.tax