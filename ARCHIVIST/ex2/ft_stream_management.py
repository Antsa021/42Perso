import sys

lecture_reussie = False

if len(sys.argv) == 1:
    print("Usage: ft_stream_management.py <file>")
else:
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{sys.argv[1]}'")
    try:
        doc = None
        doc = open(sys.argv[1], "r")
        print("---\n")
        contenu = doc.read()
        print(contenu, end="")
        lecture_reussie = True
    except OSError as erreur:
        print(f"[STDERR] Error opening file '{sys.argv[1]}': {erreur} ",
              file=sys.stderr)
    finally:
        if doc is not None:
            doc.close()
            print("\n---")
            print(f"File '{sys.argv[1]}' closed.")


if lecture_reussie:
    print("\nTransform data:")
    print("---\n")
    splitContenue = contenu.splitlines()
    modifier = ""

    for lignes in splitContenue:
        modifier += lignes + "#" + "\n"
    print(modifier)
    print("---")
    print("Enter new file name (or empty):")
    nom_fichier = sys.stdin.readline()
    nom_fichier = nom_fichier.rstrip("\n")
    if nom_fichier == "":
        print("Not saving data.")
    else:
        print(f"Saving data to '{nom_fichier}'")
        try:
            nouvo_doc = open(nom_fichier, "w")
            try:
                nouvo_doc.write(modifier)
            finally:
                nouvo_doc.close()
        except OSError as erreur:
            print(f"[STDERR] Error opening file '{nom_fichier}': {erreur}",
                  file=sys.stderr)
            print("Data not saved.")
        else:
            print(f"`Data saved in file '{nom_fichier}'.")


print(secure_archive("test.txt", "w", "Bonjour 42"))
print(secure_archive("test.txt"))
print(secure_archive("inexistant.txt"))