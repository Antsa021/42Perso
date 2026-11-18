def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        6 / 0
    elif operation_number == 2:
        open("zerovingtun")
    elif operation_number == 3:
        "caca" + 32
    else:
        2 + 2


def test_error_types() -> None:
    print("Testing operation 0...")
    try:
        garden_operations(0)
    except (
        ValueError,
        ZeroDivisionError,
        FileNotFoundError,
        TypeError
    ) as erreur:
        print(f"Caught {erreur.__class__.__name__}: {erreur}")

    print("Testing operation 1...")
    try:
        garden_operations(1)
    except (
        ValueError,
        ZeroDivisionError,
        FileNotFoundError,
        TypeError
    ) as erreur:
        print(f"Caught {erreur.__class__.__name__}: {erreur}")

    print("Testing operation 2...")
    try:
        garden_operations(2)
    except (
        ValueError,
        ZeroDivisionError,
        FileNotFoundError,
        TypeError
    ) as erreur:
        print(f"Caught {erreur.__class__.__name__}: {erreur}")

    print("Testing operation 3...")
    try:
        garden_operations(3)
    except (
        ValueError,
        ZeroDivisionError,
        FileNotFoundError,
        TypeError
    ) as erreur:
        print(f"Caught {erreur.__class__.__name__}: {erreur}")

    print("Testing operation 4...")
    try:
        garden_operations(4)
        print("Operation completed successfully")
    except (
        ValueError,
        ZeroDivisionError,
        FileNotFoundError,
        TypeError
    ) as erreur:
        print(f"Caught {erreur.__class__.__name__}: {erreur}")

    print()
    print("All error types tested successfully!")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
