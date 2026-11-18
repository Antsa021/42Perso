class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def testing() -> None:
    print("Testing PlantError...")
    try:
        raise PlantError("The tomato plant is wilting!")
    except PlantError as erreur:
        print("Caught PlantError: ", end="")
        print(erreur)

    print()

    print("Testing WaterError...")
    try:
        raise WaterError("Not enough water in the tank!")
    except WaterError as erreur:
        print("Caught WaterError: ", end="")
        print(erreur)

    print()

    print("Testing catching all garden errors...")
    try:
        raise PlantError("The tomato plant is wilting!")
    except GardenError as erreur:
        print("Caught GardenError: ", end="")
        print(erreur)
    try:
        raise WaterError("Not enough water in the tank!")
    except GardenError as erreur:
        print("Caught GardenError: ", end="")
        print(erreur)

    print()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    print()
    testing()
