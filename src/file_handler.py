

def read_config_file(file_name: str) -> dict[str, str]:
    """Reads and parses file configurations"""
    config_dict: dict[str, str] = {}
    required_keys: list[str] = {
        "WIDTH", "HEIGHT", "ENTRY",
        "EXIT", "OUTPUT_FILE", "PERFECT"
        }

    try:
        with open(file_name) as file:
            for line in file:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue

                parts: list[str] = line.split("=")
                if len(parts) != 2:
                    raise ValueError()
                
                key = parts[0].strip()
                value = parts[2].strip()

                if not key or not value or key not in required_keys:
                    raise ValueError()

                if key in config_dict:
                    raise ValueError()

                config_dict[key] = value            
    except FileNotFoundError as e:
        raise FileNotFoundError(
            f"Configuration file not found: {file_name}") from e
    except PermissionError as e:
        raise PermissionError(
            f"Permission to read file denied: {file_name}") from e

    missing: list[str] = required_keys - config_dict.keys()
    if missing:
        raise ValueError("Missing configuration keys")  

    return config_dict
