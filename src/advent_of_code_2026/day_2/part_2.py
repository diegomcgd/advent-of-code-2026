# What distance would the program cause the robot to travel?


def main():

    waypoints_order = {"r": 7, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}

    with open("advent_of_code_2026/day_2/input", mode="r", encoding="UTF_8") as file:
        route = file.read().removesuffix("\n")
        route = list(route)
        route.sort(key=lambda waypoint: waypoints_order[waypoint], reverse=True)

        distance = 1

        for waypoint in route:
            if waypoints_order[waypoint] == distance % 6:
                distance += 6
                continue

            next_point_distance = waypoints_order[waypoint] - (distance % 6)

            if next_point_distance < 0:
                distance += 6 + next_point_distance
            else:
                distance += next_point_distance

        print(distance - 1)


if __name__ == "__main__":
    main()
