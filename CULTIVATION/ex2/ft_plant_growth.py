#!/usr/bin/env python3

class Plant:
    nom: str
    taille: float
    age_jours: int

    def show(self) -> None:
        print(f"{self.nom}: {self.taille:.1f}cm, {self.age_jours} days old")

    def grow(self, increment: float) -> None:
        self.taille += increment

    def age(self, increment: int) -> None:
        self.age_jours += increment


plant1 = Plant()
plant1.nom = "Rose"
plant1.taille = 25
plant1.age_jours = 30

initial = plant1.taille

print("=== Garden Plant Growth ===")
plant1.show()

for jour in range(1, 8):
    plant1.grow(0.8)
    plant1.age(1)
    print(f"=== Day {jour} ===")
    plant1.show()

final = plant1.taille - initial

print(f"Growth this week: {final:.1f}cm")
