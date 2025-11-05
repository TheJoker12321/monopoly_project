from monopoly.tiles.propertytile import PropertyTile


class RainTile(PropertyTile):
    def time_move(self):
        if self.status == "Requires payment":
            self.time += 1

    def buy_two_train(self):
        if self.time == 2:
            self.rent += 100
            self.price += 100
            return True
        return False
