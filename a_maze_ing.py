import sys
import src
import numpy


def main() -> None:

    config_dict = src.read_config_file(sys.argv[1])
    
    # for k, v in config_dict.items():
        # print(f"{k}: {v}")


    np_matrix = numpy.random.randint(0, 2, size=(config_dict["HEIGHT"], config_dict["WIDTH"]))


    for r in np_matrix:
        for c in r:
            if c == 0:
                print("+", end="")
            else:
                print(" ", end="")
        print()


if __name__ == "__main__":
    main()
