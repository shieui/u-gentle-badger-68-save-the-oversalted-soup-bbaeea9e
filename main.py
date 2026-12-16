"""A twenty-minute rescue for a full pot of oversalted vegetable soup.

The plan is kept as a list of timed steps so each amount stays easy
to audit, and the finished text is checked against both the
120-word brief and the 780-character gate before it is written.
"""

import os

STEPS = [
    "Stop simmering; ladle out and reserve 2 cups of broth (2 minutes).",
    "Add 3 cups hot water, 2 diced potatoes and 1 cup unsalted cooked "
    "rice or lentils; simmer 12 minutes, until the potato is tender.",
    "Stir in 1 tablespoon lemon juice or vinegar, 1 teaspoon sugar and "
    "2 tablespoons olive oil or cream; taste.",
    "Still salty? Add another cup of water and a handful of frozen peas, "
    "simmer 3 minutes, and return reserved broth only by the spoonful.",
    "Serve with unsalted bread or 1 spoonful of plain yoghurt per bowl.",
]
WHY = ("Why: dilution plus unsalted bulk spreads the same salt through "
       "more food, while acid and fat soften its bite.")


def compose() -> str:
    numbered = [f"{n}. {step}" for n, step in enumerate(STEPS, start=1)]
    text = "\n".join([*numbered, WHY])
    if len(text) > 780:
        raise ValueError(f"plan is {len(text)} characters, over the 780 gate")
    if len(text.split()) > 120:
        raise ValueError(f"plan is {len(text.split())} words, over the 120 brief")
    # Every step must carry a concrete amount or time, and the plan
    # must end with its one line on why the fix works.
    for step in STEPS:
        if not any(ch.isdigit() for ch in step):
            raise ValueError(f"step lacks an amount or time: {step}")
    if not WHY.startswith("Why:"):
        raise ValueError("the closing line must explain why it works")
    return text


def emit(text: str) -> None:
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    staging = target + ".part"
    with open(staging, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(staging, 0o644)  # the file we made, never the directory
    os.replace(staging, target)


if __name__ == "__main__":
    emit(compose())
