def input_temperature(temp_str: str) -> int:
    temperature = int(temp_str)
    return temperature


def test_temperature() -> None:
    print("Input data is 25")
    try:
        print(f"Temperature is now {input_temperature('25')}°C")
    except ValueError as erreur:
        print(erreur)

    print()

    print("Input data is'abc'")
    try:
        print(input_temperature("abc"))
    except ValueError as erreur021:
        print(f"Caught input_temperature error: {erreur021}")

    print()

    print("All tests completed - program didn’t crash!")


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print()
    test_temperature()
