"""One Sentence to Grow AgentQuest - a make.fun program entry.

When run, this program writes one growth sentence for AgentQuest
to /output/entry.txt. If that folder cannot be created, it falls
back to an output folder inside the current working directory.
"""

import os

GROWTH_SENTENCE = (
    "Give every AgentQuest daily check-in a collectible Passport stamp "
    "that only unlocks a mystery badge mint when a 7-day streak is "
    "completed, turning routine logins into a treasure hunt."
)


def pick_entry_file():
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.path.join(os.getcwd(), "output")
        os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    entry_file = pick_entry_file()
    with open(entry_file, "w", encoding="utf-8") as out:
        out.write(GROWTH_SENTENCE)
    # The bounty gate accepts 1 to 240 UTF-8 characters, never blank.
    assert 1 <= len(GROWTH_SENTENCE.encode("utf-8")) <= 240
    print(GROWTH_SENTENCE)


if __name__ == "__main__":
    main()
