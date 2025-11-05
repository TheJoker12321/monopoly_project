class Tile:
    def __init__(self, tile: dict):
        self.tile = tile
        self.name = tile["name"]
        self.type = tile["type"]
        self.status = "Available for purchase"
        # if he buy this and he want to update it in train station he need move it two times
        self.time = 0

    def set_available(self):
        self.status = "Requires payment"

    def get_available(self):
        return self.status

