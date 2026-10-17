

class Config():
    def __init__(self, data: dict[str, str]):
        try:
            self.width: int = int(data["WIDTH"])
            self.heigth: int = int(data["HEIGTH"])
            self.entry: tuple[int, int] = self.parse_coordinates(data["ENTRY"])
            self.exit: tuple[int, int] = self.parse_coordinates(data["EXIT"])
            self.perfect: bool = self.parse_perfect(data["PERFECT"])
        except ValueError() as e:
            raise ValueError(f"Invalid configuration value: {e}")
    
    @staticmethod
    def parse_coordinates(value: str) -> tuple[int, int]:
        parts = value.split(",")
        if len(parts) != 2:
            raise ValueError("Coordinates must contain two values.")
        return (int(parts[0]), int(parts[1]))

    @staticmethod
    def parse_perfect(flag: str) -> bool:
        flag = flag.lower()
        if flag not in ("true", "false"):
            raise ValueError("PERFECT must be True or False.")
        return flag == "true"