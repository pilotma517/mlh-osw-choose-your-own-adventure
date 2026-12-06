#!/usr/bin/env python3
"""A short command-line choose-your-own-adventure game.

Built for MLH Global Hack Week: Open Source Week
challenge "Use GitHub Copilot to Build a Simple Application."
"""

STORY = {
    "start": {
        "text": "You wake up in a quiet open-source lab. A blinking terminal and a dusty notebook sit on the desk. What do you do?",
        "choices": {
            "1": ("Open the terminal", "terminal"),
            "2": ("Read the notebook", "notebook"),
        },
    },
    "terminal": {
        "text": "The terminal prints: 'COMMIT YOUR COURAGE.' A single command waits: git init. What now?",
        "choices": {
            "1": ("Run git init and start a project", "ship"),
            "2": ("Back away and check the notebook first", "notebook"),
        },
    },
    "notebook": {
        "text": "The notebook is full of half-finished ideas and a map of a festival called Open Source Week. A page is marked 'Ship something small today.'",
        "choices": {
            "1": ("Go back and use the terminal", "terminal"),
            "2": ("Follow the map out of the lab", "festival"),
        },
    },
    "festival": {
        "text": "You step into a lively hall of builders. Someone hands you a badge and asks if you brought a project.",
        "choices": {
            "1": ("Return to the lab and ship a tiny game", "ship"),
            "2": ("Wander the hall without building anything", "wander"),
        },
    },
    "wander": {
        "text": "You collect stickers, but the empty repo still nags at you. Maybe it is not too late to build.",
        "choices": {
            "1": ("Go ship the tiny game", "ship"),
        },
    },
    "ship": {
        "text": "You write a small adventure, push it to GitHub, and watch the first commit land. You shipped something today. The end!",
        "choices": {},
    },
}


def play() -> None:
    print("=== Open Source Week Adventure ===\n")
    scene = "start"
    while True:
        node = STORY[scene]
        print(node["text"])
        if not node["choices"]:
            print("\nThanks for playing!")
            return
        print()
        for key, (label, _) in node["choices"].items():
            print(f"  {key}) {label}")
        choice = input("\nChoose: ").strip()
        if choice in node["choices"]:
            scene = node["choices"][choice][1]
            print()
        else:
            print("Please pick a listed number.\n")


if __name__ == "__main__":
    play()

































































