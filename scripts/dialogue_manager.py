
DIALOGUES = [
    {
        "scene": 1,
        "speaker": "Leo",
        "text": "I have an idea!"
    },
    {
        "scene": 1,
        "speaker": "Mia",
        "text": "What is happening, Leo?"
    },
    {
        "scene": 2,
        "speaker": "Leo",
        "text": "Let's work together!"
    },
    {
        "scene": 3,
        "speaker": "Mia",
        "text": "That was wonderful!"
    }
]


def show_dialogues():
    print("ARCLIVIO DIALOGUE MANAGER")
    print("------------------------")

    for dialogue in DIALOGUES:
        print("Scene:", dialogue["scene"])
        print("Speaker:", dialogue["speaker"])
        print("Dialogue:", dialogue["text"])
        print("------------------------")


show_dialogues()

def count_dialogues():
    total = len(DIALOGUES)
    print("Total Dialogues:", total)

count_dialogues()
def show_scene_dialogues(scene_number):
    print("DIALOGUES FOR SCENE:", scene_number)

    for dialogue in DIALOGUES:
        if dialogue["scene"] == scene_number:
            print(dialogue["speaker"], ":", dialogue["text"])

show_scene_dialogues(2)
