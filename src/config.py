

class Config():
    KEYS: set[str] = {
        "WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE", "PERFECT"
        }

    def __init__(self, data: dict[str, str]):
        try:
            self.width: int = int(data["WIDTH"])
            self.height: int = int(data["HEIGHT"])
            self.entry: tuple[int, int] = self.parse_coordinates(data["ENTRY"])
            self.exit: tuple[int, int] = self.parse_coordinates(data["EXIT"])
            self.perfect: bool = self.parse_perfect(data["PERFECT"])
            self.output_file: str = data["OUTPUT_FILE"]
        except ValueError as e:
            raise ValueError(f"Invalid configuration value: {e}")
        self._validate_bounds()

    def _validate_bounds(self) -> None:
        """Checks if configuration values are inside bounds."""
        entry_x, entry_y = self.entry
        exit_x, exit_y = self.exit

        if not (0 <= entry_x < self.width and 0 <= entry_y < self.height):
            raise ValueError(
                f"ENTRY {self.entry} out of maze bounds ({self.width}x{self.height}).")
        if not (0 <= exit_x < self.width and 0 <= exit_y < self.height):
            raise ValueError(
                f"EXIT {self.exit} out of maze bounds ({self.width}x{self.height}).")
        if self.entry == self.exit:
            raise ValueError("ENTRY and EXIT coordinates cannot be identical.")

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

    @classmethod
    def read_config_file(cls, path: str) -> "Config":
        """Reads and parses file configurations"""
        config_dict: dict[str, str] = {}

        try:
            with open(path) as file:
                for line in file:
                    line = line.strip()
                    if not line or line.startswith("#"):
                        continue

                    parts: list[str] = line.split("=", 1)
                    if len(parts) != 2:
                        raise ValueError(
                            f"Line format must be KEY=VALUE. Got '{line}'")
                    
                    key = parts[0].strip()
                    value = parts[1].strip()

                    if not key or not value or key not in cls.KEYS:
                        raise ValueError(
                            f"Missing or invalid key detected: '{key}'")

                    if key in config_dict:
                        raise ValueError(
                            f"Duplicate key detected in configuration: '{key}'")

                    config_dict[key] = value            
        except FileNotFoundError as e:
            raise FileNotFoundError(
                f"Configuration file not found: {path}") from e
        except PermissionError as e:
            raise PermissionError(
                f"Permission to read file denied: {path}") from e

        missing: set[str] = cls.KEYS - config_dict.keys()
        if missing:
            raise ValueError(f"Missing configuration keys: '{missing}'")  

        return cls(config_dict)
