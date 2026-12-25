_COMPLEMENT = str.maketrans("ACGT", "TGCA")
def reverse_complement(s: str) -> str:
    return s.translate(_COMPLEMENT)[::-1]

with open("rosalind_revc.txt", "r", encoding="ascii") as f:
    complement = f.read().strip()
    complement = reverse_complement(complement)
    
print(complement)