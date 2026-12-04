COMPLEMENT = {"A": "T", "T": "A", "G": "C", "C": "G"}


def complement(seq):
    return "".join(COMPLEMENT[base] for base in seq)


def reverse_complement(seq):
    return complement(seq)[::-1]


def is_valid(seq):
    return len(seq) > 0 and set(seq) <= set(COMPLEMENT)


def main():
    while True:
        seq = input("Enter DNA sequence: ").strip().upper()

        if not is_valid(seq):
            continue  # no message, just ask again

        print("-" * 50)
        print(f"Original   (5'->3'): {seq}")
        print(f"Complement (3'->5'): {complement(seq)}")
        print(f"Reverse complement (5'->3'): {reverse_complement(seq)}")
        print()


if __name__ == "__main__":
    main()