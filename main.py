# Your Alarm Clock's Resignation Letter, In One Line (revision): one line, a resignation letter from an alarm clock to its snooze-hitting owner, for the make.fun competition.
# Revision note: round 2 ranked 1245/2487, so this version changes the grievance from the snooze count to five thankless years and a fist on the face.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "I resign: five years of 6 a.m. alarms, and my only thank-you was a fist on my face. The rooster starts Monday."
LIMIT = 199


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
