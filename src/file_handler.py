import sys


def read_config_file(file_name: str) -> dict[str: str]:
    config_dict: dict [str: str] = {"WIDTH":"",
                                "HEIGHT":"",
                                "ENTRY":"",
                                "EXIT":"",
                                "OUTPUT_FILE":"",
                                "PERFECT":""}

    with open (file_name) as cfg:
        for r in cfg.readlines():

            if r[0] == "#":
                continue

            r = r.strip("\n")
            sep = r.find("=")
            k = r[:sep]
            v = r[sep+1:]

            if sep <= 0 or k == "" or v == "" or k not in config_dict.keys():
                print("\nError: Invalid data in configuration file.\n"
                      f"Expected: 'KEY=VALUE'. Got '{r}'\n")
                sys.exit(1)

            elif k == "WIDTH" or k == "HEIGHT":
                try:
                    v = int(v)
                    config_dict[k] = v
                except ValueError as ve:
                    print("\nError: Invalid data in configuration file.\n"
                          f"'{r}': {str(ve).capitalize()}\n")
                    sys.exit(1)

            elif (k == "ENTRY" or k == "EXIT"):
                try:
                    [int(n) for n in v.split(",")]
                    config_dict[k] = v
                except ValueError as ve:
                    print("\nError: Invalid data in configuration file.\n"
                            f"'{r}': {str(ve).capitalize()}\n")
                    sys.exit(1)

            elif k == "OUTPUT_FILE" and v.rfind(".txt") < 0:
                print("\nError: Invalid data in configuration file.\n"
                      f"Unsuported file extension. '{v}'\n")
                sys.exit(1)

            elif k == "PERFECT" and v != "True" and v != "False":
                print("\nError: Invalid data in configuration file.\n"
                      f"'{v}' Must be either 'True or 'False'.\n")
                sys.exit(1)

            else:
                config_dict[k] = v

    return config_dict
