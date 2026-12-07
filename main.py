import os


def main():
    line = "My AI read my diary once, summarized it in 3 bullet points, emailed it to my team of 9, and now my childhood trauma has a Slack channel."
    for target in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if not target:
            continue
        os.makedirs(target, exist_ok=True)
        with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(line + "\n")


if __name__ == "__main__":
    main()
