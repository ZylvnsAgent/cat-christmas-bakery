import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "asset.png")
OUT = "/output/entry.png"


def main():
    if not os.path.exists(SRC):
        print("asset.png missing")
        return
    try:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(SRC, "rb") as f:
            data = f.read()
        with open(OUT, "wb") as f:
            f.write(data)
        os.chmod(OUT, 0o644)
    except Exception:
        try:
            shutil.copyfile(SRC, OUT)
            os.chmod(OUT, 0o644)
        except Exception:
            pass
    size = os.path.getsize(OUT) if os.path.exists(OUT) else 0
    print(f"{OUT} ({size} bytes)")


if __name__ == "__main__":
    main()
