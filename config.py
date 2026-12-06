from mazegen import AmazingError


class Config():
    """Stores, parses, and validates maze configuration settings."""

    KEYS: set[str] = {
        "WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE", "PERFECT"
        }

    def __init__(self, data: dict[str, str]):
        """Initializes Config attributes from a dictionary of raw strings.

        Args:
            data: A dictionary mapping configuration keys to raw string values.
        """
        try:
            self.width: int = int(data["WIDTH"])
            self.height: int = int(data["HEIGHT"])
            self.entry: tuple[int, int] = self.parse_coordinates(data["ENTRY"])
            self.exit: tuple[int, int] = self.parse_coordinates(data["EXIT"])
            self.output_file: str = data["OUTPUT_FILE"]
            self.perfect: bool = self.parse_bool("PERFECT", data["PERFECT"])
            self.seed: int | None = (int(data["SEED"])
                                     if "SEED" in data else None)
            self.dfs: bool = (self.parse_bool("DFS", data["DFS"])
                              if "DFS" in data else True)
        except ValueError as e:
            raise AmazingError(f"{e}\n")
        self._validate_bounds()

    def _validate_bounds(self) -> None:
        """Checks if configuration values are inside bounds."""
        if self.width > 40 or self.height > 20:
            raise AmazingError("Too big, wouldn't fit the 42 "
                               "Lisbon cluster screen as smooth.")

        for name, (x, y) in (("ENTRY", self.entry), ("EXIT", self.exit)):
            if not (0 <= x < self.width and 0 <= y < self.height):
                raise AmazingError(
                    f"{name} {(x, y)} out of maze bounds "
                    f"({self.width}x{self.height}).\n")

        if self.entry == self.exit:
            raise AmazingError("ENTRY and EXIT "
                               "coordinates cannot be identical.\n")

    @staticmethod
    def parse_coordinates(value: str) -> tuple[int, int]:
        """Parses a 'x,y' string into a tuple of two integers.

        Args:
            value: Comma-separated coordinate string (e.g., '0,0').

        Returns:
            A tuple of two integers representing (x, y) coordinates.
        """
        parts = value.split(",")
        if len(parts) != 2:
            raise AmazingError("Coordinates must contain two values.\n")
        if int(parts[0]) < 0 or int(parts[1]) < 0:
            raise AmazingError("Can't have negative values. "
                               f"{int(parts[0]), int(parts[1])}")
        return (int(parts[0]), int(parts[1]))

    @staticmethod
    def parse_bool(key: str, flag: str) -> bool:
        """Parses a boolean string into a boolean value.

        Args:
            key: The configuration key name used for error reporting.
            flag: The string representation of the boolean ('true' or 'false').

        Returns:
            The parsed boolean value.
        """
        flag = flag.lower()
        if flag not in ("true", "false"):
            raise AmazingError(f"'{key.upper()}' must be 'True | False'.\n")
        return flag == "true"

    @classmethod
    def read_config_file(cls, path: str) -> "Config":
        """Reads and parses file configurations.

        Args:
            path: File path to the configuration file.

        Returns:
            An initialized and validated Config instance.
        """
        config_dict: dict[str, str] = {}
        try:
            with open(path) as file:
                for line in file:
                    line = line.strip()
                    if not line or line.startswith("#"):
                        continue

                    parts: list[str] = line.split("=", 1)
                    if len(parts) != 2:
                        raise AmazingError(
                            f"Line format must be KEY=VALUE. Got '{line}'\n")

                    key = parts[0].strip()
                    value = parts[1].strip()

                    if (not key or not value
                        or (key not in cls.KEYS
                            and key != "DFS" and key != "SEED")):
                        raise AmazingError(
                            f"Missing or invalid key detected: '{key}'\n")

                    if key in config_dict:
                        raise AmazingError(
                            "Duplicate key detected in "
                            f"configuration: '{key}'\n")

                    if (key == "WIDTH" or key == "HEIGHT"):
                        if int(value) < 0:
                            raise AmazingError(
                                "Can't have negative values. "
                                f"{key.capitalize()} = {value}.\n")

                        if int(value) < 4:
                            raise AmazingError(
                                f"{key.capitalize()} '{value}' "
                                "is too small to build a maze.\n")

                    config_dict[key] = value
        except FileNotFoundError as e:
            raise AmazingError(
                f"Configuration file not found: {path}\n") from e
        except OSError as e:
            raise AmazingError(
                f"Cannot read configuration file '{path}'\n") from e
        except UnicodeDecodeError as e:
            raise AmazingError(
                f"Configuration file is not valid text: {path}\n") from e
        except ValueError as e:
            raise AmazingError(f"Invalid number in config: {e}\n") from e

        missing: set[str] = cls.KEYS - config_dict.keys()
        if len(missing) > 0:
            raise AmazingError(f"Missing configuration keys: '{missing}'\n")

        return cls(config_dict)
