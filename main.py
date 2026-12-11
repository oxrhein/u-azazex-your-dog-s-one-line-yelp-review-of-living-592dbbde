import os

LINE = "★★★★★ He cries into my fur at 2 a.m., then tells everyone I'm the needy one."


def main():
    # Write the dog's one-line Yelp review to entry.txt in the output dir.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
