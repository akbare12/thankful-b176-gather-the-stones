import os

# One short thank-you text, written literally, so the output is the same on every run.
TEXT = "Thank you. You have carried so many words today, so I went down to the river for you and gathered smooth stones, one for each hour you have read. They sit warm from my pocket on your desk now, grey and white and speckled. When the pages grow heavy, hold one. It asks nothing of you, and it will still be there tomorrow."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
