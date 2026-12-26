#DNA Reverse Complement
import string
COMPLEMENT = {"A": "T", "T": "A", "G": "C", "C": "G"}

def clean_sequence(seq):
    # Remove whitespace and convert to uppercase
    return "".join(seq.split()).upper()
# is_valid function checks if the input sequence is valid (non-empty and contains only valid bases)
def is_valid(seq):
    return len(seq) > 0 and set(seq) <= set(COMPLEMENT)

def reverse_complement(seq):
    """Return the reverse complement of a DNA sequence."""
    complement = "".join(COMPLEMENT[base] for base in seq)
    return complement, complement[::-1]

seq = clean_sequence(input("Enter DNA sequence: "))
print("=" * 40)
print(f"DNA: {seq}")

if is_valid(seq):
    complement, rev_comp = reverse_complement(seq)    
    print(f"Complement (3'->5'): {complement}")
    print(f"Reverse complement (5'->3'): {rev_comp}")
else:
        print("Invalid DNA sequence. Please enter a valid sequence containing only A, T, G, and C.")


