COMPLEMENT = {"A": "T", "T": "A", "G": "C", "C": "G"}

# complement function returns the complement of a DNA sequence
def complement(seq):
    return "".join(COMPLEMENT[base] for base in seq)


# reverse_complement function returns the reverse complement of a DNA sequence
def reverse_complement(seq):
    return complement(seq)[::-1]

# is_valid function checks if the input sequence is valid (non-empty and contains only valid bases)
def is_valid(seq):
    return len(seq) > 0 and set(seq) <= set(COMPLEMENT)

# main function handles user input and displays the original, complement, and reverse complement sequences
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