CHARACTERS = [
    {
        "name": "Leo",
        "role": "Main Character",
        "voice": "leo"
    },
    {
        "name": "Mia",
        "role": "Main Character",
        "voice": "mia"
    }
]


def show_characters():
    print("ARCLIVIO CHARACTER MANAGER")
    print("--------------------------")

    for character in CHARACTERS:
        print("Name:", character["name"])
        print("Role:", character["role"])
        print("Voice:", character["voice"])
        print("--------------------------")


show_characters()
def count_characters():
    total = len(CHARACTERS)
    print("Total Characters:", total)

count_characters()
def find_character(name):
    for character in CHARACTERS:
        if character["name"] == name:
            print("Character Found!")
            print("Name:", character["name"])
            print("Role:", character["role"])
            print("Voice:", character["voice"])
            return

    print("Character Not Found!")


find_character("Mia")
