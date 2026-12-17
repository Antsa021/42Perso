#!/usr/bin/env python3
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


if __name__ == "__main__":
    print("Creation plante ")
    plant1 = Plant("Tulipe", 15, 10)
    plant1.show()

    print("\nTest getters")
    print("Taille :", plant1.get_height())
    print("Age :", plant1.get_age())

    print("\n3. Modifications valides")
    plant1.set_height(25)
    plant1.set_age(30)
    plant1.show()

    print("\n4. Modifications invalides")
    plant1.set_height(-10)
    plant1.set_age(-5)
    plant1.show()

    print("\n5. Verif anciennes valeurs ")
    print("Taille conservee :", plant1.get_height())
    print("Age conserve :", plant1.get_age())

    print("\n6. Creation avec valeurs invalides")
    plant2 = Plant("Cactus", -20, -15)
    plant2.show()
