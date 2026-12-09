import os

SENTENCE = "Give every AgentQuest daily check-in a collectible Passport stamp that only unlocks a mystery badge mint when a 7-day streak is completed, turning routine logins into a treasure hunt."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    print(SENTENCE)

if __name__ == "__main__":
    main()
