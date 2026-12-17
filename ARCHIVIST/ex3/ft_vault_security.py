def secure_archive(nom_fichier: str, action: str = "r",
                   contenu: str = "") -> tuple[bool, str]:
    try:
        if action == "r":
            with open(nom_fichier, "r") as objetfichier:
                contenu = objetfichier.read()
            return (True, contenu)
        elif action == "w":
            with open(nom_fichier, "w") as objetfichier:
                objetfichier.write(contenu)
            return (True, "Content successfully written to file")
        else:
            return (False, "action invalide")
    except OSError as erreur:
        return (False, str(erreur))


print(secure_archive("caca", "w", "Bonjour 42"))
print(secure_archive("test.txt"))
print(secure_archive("inexistant.txt"))