# Find the product of the three IDs which appear least often


def main():

    winners = {
        "first": {"id": 0, "occurrences": 10},
        "second": {"id": 0, "occurrences": 10},
        "third": {"id": 0, "occurrences": 10},
    }

    with open("advent_of_code_2026/day_1/input", mode="r", encoding="UTF_8") as file:
        # create a list with all the values
        ids_list = file.read().split()

        # create a set with all the values
        ids_set = set(ids_list)

        for id in ids_set:
            occurrences = ids_list.count(id)

            if occurrences < winners["first"]["occurrences"]:
                winners["third"] = winners["second"].copy()
                winners["second"] = winners["first"].copy()

                winners["first"]["id"] = id
                winners["first"]["occurrences"] = occurrences

            elif occurrences < winners["second"]["occurrences"]:
                winners["third"] = winners["second"].copy()
                winners["second"]["id"] = id
                winners["second"]["occurrences"] = occurrences

            elif occurrences < winners["third"]["occurrences"]:
                winners["third"]["id"] = id
                winners["third"]["occurrences"] = occurrences

    print(winners)
    result = (
        int(winners["first"]["id"])
        * int(winners["second"]["id"])
        * int(winners["third"]["id"])
    )
    print(f"The solution is: {result}")


if __name__ == "__main__":
    main()
