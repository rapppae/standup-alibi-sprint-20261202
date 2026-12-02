"""Entry for make.fun bounty "Standup Alibi Sprint".
Entry text (revised v2): Sorry I missed standup, my dog learned to open doors, let the Roomba out, and now both of them are holding my laptop hostage until I attend their meeting first.
Limit: One sentence. No trailing newline is written.
"""
import os
ENTRY = "Sorry I missed standup, my dog learned to open doors, let the Roomba out, and now both of them are holding my laptop hostage until I attend their meeting first."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
