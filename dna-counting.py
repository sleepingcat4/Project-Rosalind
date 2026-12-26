def count_sequence(s : str) -> tuple[int, int, int, int]:
    lut = {ord('A'): 0, ord('C'): 1, ord('G'): 2, ord('T'): 3} # ord -> ordinal func in py # returns the ASCII char
    counts = [0, 0, 0, 0]
    for ch in s.strip():
        counts[lut[ord(ch)]] += 1
    return tuple(counts)

with open("rosalind_dna.txt", "r", encoding="ascii") as f:
    s = f.read().strip()
print(*count_sequence(s))

# def count_dna_cpython(s : str) -> tuple[int, int, int, int]:
#   return s.count('A'), s.count('C'), s.count('G'), s.count('T') 
#