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
        self._stats = Plant.Stats()

    def show(self) -> None:
        print(f"{self.nom}: {self._taille:.1f}cm, {self._age_jours} days old")
        self._stats.incrementer_show()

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
        self._stats.incrementer_grow()

    def age(self, increment: int) -> None:
        self.set_age(self._age_jours + increment)
        self._stats.incrementer_age()

    @staticmethod
    def sup365(nombre: int) -> bool:
        return nombre > 365

    @classmethod
    def creer_plant_inconnue_au_bataillon(cls) -> "Plant":
        return cls("Unknown plant", 0, 0)

    class Stats:
        def __init__(self) -> None:
            self._grow_compteur = 0
            self._age_compteur = 0
            self._show_compteur = 0

        def incrementer_grow(self) -> None:
            self._grow_compteur += 1

        def incrementer_age(self) -> None:
            self._age_compteur += 1

        def incrementer_show(self) -> None:
            self._show_compteur += 1

        def show(self) -> None:
            print(
                f"Stats: {self._grow_compteur} grow, "
                f"{self._age_compteur} age, "
                f"{self._show_compteur} show"
            )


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
        self._tree_stats = Tree.TreeStats()
        self._stats = self._tree_stats

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(
            f"Tree {self.nom} now produces a shade of "
            f"{self._taille:.1f}cm long and "
            f"{self.trunk_diameter:.1f}cm wide."
        )
        self._tree_stats.incrementer_shade()

    class TreeStats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_compteur = 0

        def incrementer_shade(self) -> None:
            self._shade_compteur += 1

        def show(self) -> None:
            super().show()
            print(f"{self._shade_compteur} shade")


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


class Seed(Flower):
    def __init__(
        self, name: str, longueur: float, age: int, couleur: str
    ) -> None:
        super().__init__(name, longueur, age, couleur)
        self.nb_graine = 0

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.nb_graine}")

    def bloom(self) -> None:
        super().bloom()
        self.nb_graine += 42


def display_stats(objet: Plant) -> None:
    objet._stats.show()


if __name__ == "__main__":
    print("=== Garden statistics ===")

    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.sup365(30)}")
    print(f"Is 400 days more than a year? -> {Plant.sup365(400)}")

    print("\n=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()
    print("[statistics for Rose]")
    display_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8)
    rose.bloom()
    rose.show()
    print("[statistics for Rose]")
    display_stats(rose)

    print("\n=== Tree")
    oak = Tree("Oak", 200, 365, 5.0)
    oak.show()
    print("[statistics for Oak]")
    display_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    display_stats(oak)

    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    print("[statistics for Sunflower]")
    display_stats(sunflower)

    print("\n=== Anonymous")
    unknown = Plant.creer_plant_inconnue_au_bataillon()
    unknown.show()
    print("[statistics for Unknown plant]")
    display_stats(unknown)
