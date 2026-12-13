import os

SENTENCE = "$43,500 as year-end option expiration forces dealers to dump spot collateral into thinning holiday liquidity."

def main():
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        file_path = os.path.join(output_dir, "entry.txt")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        file_path = "entry.txt"
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)

if __name__ == "__main__":
    main()
