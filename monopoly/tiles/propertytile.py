from monopoly.tiles.tiles import Tile


class PropertyTile(Tile):
    def __init__(self, tiles):
        super().__init__(tiles)
        self.name = tiles["name"]
        self.city = tiles["city"]
        self.price = tiles["price"]
        self.rent = tiles["rent"]
        self.owner = self.status

    def buy(self):
        if self.status == "Available for purchase":
            return True
        return False

    def rent(self):
        if self.status == "Requires payment":
            return True
        return False

