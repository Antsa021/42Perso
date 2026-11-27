import sys

if len(sys.argv) == 1:
    print("Usage: ft_ancient_text.py <file>")
else:
    try:
        doc = None
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{sys.argv[1]}'")
        doc = open(sys.argv[1], "r")
        print("---\n")
        contenu = doc.read()
        print(contenu, end="")
    except OSError as erreur:
        print(f"Error opening file '{sys.argv[1]}': {erreur} ")
    finally:
        if doc is not None:
            doc.close()
            print("\n---")
            print(f"File '{sys.argv[1]}' closed.")
