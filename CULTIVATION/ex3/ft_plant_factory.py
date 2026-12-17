class Plant:
    def __init__(self, name: str, longueur: float, age: int) -> None:
        self.nom = name
        self.taille = longueur
        self.age_jours = age

    def show(self) -> None:
        print(f"{self.nom}: {self.taille:.1f}cm, {self.age_jours} days old")


plant1 = Plant("Rose", 25, 30)
plant2 = Plant("Oak", 200, 365)
plant3 = Plant("Cactus", 5, 90)
plant4 = Plant("Sunflower", 80, 45)
plant5 = Plant("Fern", 15, 120)

print("=== Plant Factory Output ===")
print("Created: ", end="")
plant1.show()
print("Created: ", end="")
plant2.show()
print("Created: ", end="")
plant3.show()
print("Created: ", end="")
plant4.show()
print("Created: ", end="")
plant5.show()
