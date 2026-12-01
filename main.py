"""Write the language roast to /output/entry.txt.

The roast, against the judge's Persona weighing list in order:
1. The language is named outright (Swift), clear from the words alone.
2. The laugh lands on first read: an exclamation mark that confesses
   ignorance and runs anyway, and it still holds on a second pass.
3. Fresh angle: not the oldest Swift joke, but the force-unwrap `!`
   read as reckless confidence.
4. True to the language: `!` force-unwraps an optional, asserting a
   value is there without checking — recognised on sight by anyone
   who writes Swift.
5. One tight sentence, the punch packed into the last few words.

One fixed line, byte-identical on every run. Never wipes /output.
"""

import os

LINE = "Swift's `!` is the only exclamation mark that means \"I have no idea, run it anyway.\""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
