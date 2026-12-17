class Plant:
    def __init__(self, name: str, longueur: float, age: int) -> None:
        self.nom = name
        if longueur >= 0:
            self._taille = longueur
        else:
            print("Erreur : taille invalide")
            self._taille = 0
        if age >= 0:
            self._age_jours = age
        else:
            print("Erreur : age invalide")
            self._age_jours = 0

    def show(self) -> None:
        print(f"{self.nom}: {self._taille:.1f}cm, {self._age_jours} days old")

    def get_height(self) -> float:
        return self._taille

    def get_age(self) -> int:
        return self._age_jours

    def set_height(self, longueur: float) -> None:
        if longueur >= 0:
            self._taille = longueur
        else:
            print("Erreur : taille invalide")

    def set_age(self, age: int) -> None:
        if age >= 0:
            self._age_jours = age
        else:
            print("Erreur : age invalide")

    def grow(self, increment: float) -> None:
        self.set_height(self._taille + increment)

    def age(self, increment: int) -> None:
        self.set_age(self._age_jours + increment)


class Flower(Plant):
    def __init__(
        self, name: str, longueur: float, age: int, couleur: str
    ) -> None:
        super().__init__(name, longueur, age)
        self.color = couleur
        self.bloomed = False

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if self.bloomed:
            print(f"{self.nom} is blooming beautifully!")
        else:
            print(f"{self.nom} has not bloomed yet")

    def bloom(self) -> None:
        self.bloomed = True


class Tree(Plant):
    def __init__(
        self, name: str, longueur: float, age: int, tronc_taille: float
    ) -> None:
        super().__init__(name, longueur, age)
        self.trunk_diameter = tronc_taille

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(
            f"Tree {self.nom} now produces a shade of "
            f"{self._taille:.1f}cm long and "
            f"{self.trunk_diameter:.1f}cm wide."
        )


class Vegetable(Plant):
    def __init__(
        self, name: str, longueur: float, age: int, saison: str
    ) -> None:
        super().__init__(name, longueur, age)
        self.harvest_season = saison
        self.nutritional_value = 0

    def show(self) -> None:
        super().show()
        print(
            f"Harvest season: {self.harvest_season}\n"
            f"Nutritional value: {self.nutritional_value}"
        )

    def grow(self, increment: float) -> None:
        super().grow(increment)
        self.nutritional_value += 1

    def age(self, increment: int) -> None:
        super().age(increment)
        self.nutritional_value += 1


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    print("\n=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()

    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("\n=== Tree")
    oak = Tree("Oak", 200, 365, 5.0)
    oak.show()

    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("\n=== Vegetable")
    tomato = Vegetable("Tomato", 5, 10, "April")
    tomato.show()

    print("[make tomato grow and age for 20 days]")
    for _ in range(10):
        tomato.grow(4.2)
        tomato.age(2)

    tomato.show()
