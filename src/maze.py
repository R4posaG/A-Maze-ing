

class Maze():
    def __init__(self, configs: dict):
        self.width: int = configs["WIDTH"]
        self.height: int = configs["HEIGTH"]
        self.entry: tuple[int, int] = configs["ENTRY"].split(",").strip()
        self.exit: tuple[int, int] = configs["EXIT"].split(",").strip()
        self.perfect: bool = configs["PERFECT"]
    pass
