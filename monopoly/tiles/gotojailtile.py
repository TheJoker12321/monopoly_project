from monopoly.tiles.tiles import Tile


class GoToJailTile(Tile):
    def go_to_jail(self):
        self.tile = {"name": "Jail", "type": "jail", "city": None}
