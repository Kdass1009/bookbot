import sys


def get_book_text(path):
    with open(path) as f:
        return f.read()


def get_word_count(text):
    words = text.split()
    print(f"Found {len(words)} total words")


def get_num_chars(text):
    char_counts = {}
    for char in text.lower():
        if char in char_counts:
            char_counts[char] += 1
        else:
            char_counts[char] = 1
    return char_counts


def sort_on(item):
    return item["num"]


def get_report(path):
    text = get_book_text(path)

    char_count = get_num_chars(text)
    listed = []
    for k, v in char_count.items():
        listed.append({"char": k, "num": v})
    listed.sort(reverse=True, key=sort_on)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}")
    print("----------- Word Count ----------")
    get_word_count(text)
    print("--------- Character Count -------")

    for item in listed:
        print(f"{item['char']}: {item['num']}")
    print("============= END ===============")


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    path = sys.argv[1]
    get_report(path)


if __name__ == "__main__":
    main()