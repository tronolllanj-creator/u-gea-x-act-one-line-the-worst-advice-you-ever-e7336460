import os
import sys

def main() -> None:
    TEXT = "IT guy said 'never update' so I ran Windows 7 until ransomware encrypted my thesis and the hacker emailed corrections"
    content = TEXT + "\n"
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError("content validation failed")
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, *("entry.txt",))
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    print(f"{out_path} {len(content)}")

if __name__ == "__main__":
    main()
