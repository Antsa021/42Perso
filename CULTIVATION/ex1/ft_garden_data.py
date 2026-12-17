class Plant:
    nom: str
    taille: int
    age: int

    def show(self) -> None:
        print(f"{self.nom}: {self.taille}cm, {self.age} days old")


plant1 = Plant()
plant1.nom = "Rose"
plant1.taille = 25
plant1.age = 30

plant2 = Plant()
plant2.nom = "Sunflower"
plant2.taille = 80
plant2.age = 45

plant3 = Plant()
plant3.nom = "Cactus"
plant3.taille = 15
plant3.age = 120

print("=== Garden Plant Registry ===")
plant1.show()
plant2.show()
plant3.show()
