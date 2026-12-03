# How many squares does the map contain?


def main():

    with open("advent_of_code_2026/day_3/input", mode="r", encoding="UTF_8") as input:
        # First, we create convert the string into a list of two dimensions

        trees_map = list(map(list, input.read().split()))

        count = 0

        for i in range(len(trees_map) - 1):
            for j in range(len(trees_map) - 1):
                if trees_map[i][j] != "#":
                    continue
                for z in range(j + 1, j + len(trees_map) - max(i, j)):
                    if (
                        trees_map[i][j]
                        == trees_map[i][z]
                        == trees_map[i + z - j][j]
                        == trees_map[i + z - j][z]
                    ):
                        count += 1

        print(count)


if __name__ == "__main__":
    main()
