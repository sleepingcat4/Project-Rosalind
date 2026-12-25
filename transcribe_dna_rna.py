# we are taking the stratergy of in-place replacement 
# for X char in X hat string with replacement of Y 
def transcribe_rna(t: str) -> str:
    return t.replace('T', 'U')

with open('rosalind_rna.txt', 'r', encoding="ascii") as f:
    dna = f.read().strip()
rna = transcribe_rna(dna)
print(rna)
