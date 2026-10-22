def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "packets":
        final = "available"
        print(seed_type.capitalize(), "seeds:", quantity, unit, final)
    elif unit == "grams":
        final = "total"
        print(seed_type.capitalize(), "seeds:", quantity, unit, final)
    elif unit == "area":
        final = "square meters"
        print(seed_type.capitalize(), "seeds:", "covers", quantity, final)
    else:
        print("Unknown unit type")
