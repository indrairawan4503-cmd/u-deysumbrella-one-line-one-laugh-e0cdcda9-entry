import os

LINE = "My agent filed a bug report against me: severity high, repro steps one — hand it my job, then watch me approve my own replacement."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass

if __name__ == "__main__":
    main()
