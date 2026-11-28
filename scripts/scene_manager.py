
SCENES = [
    {
        "id": 1,
        "name": "Introduction",
        "characters": ["Leo", "Mia"]
    },
    {
        "id": 2,
        "name": "Main Story",
        "characters": ["Leo", "Mia"]
    },
    {
        "id": 3,
        "name": "Conclusion",
        "characters": ["Leo", "Mia"]
    }
]


def show_scenes():
    print("ARCLIVIO SCENE MANAGER")
    print("---------------------")

    for scene in SCENES:
        print("Scene:", scene["id"])
        print("Name:", scene["name"])
        print("Characters:", scene["characters"])
        print("---------------------")


show_scenes()

