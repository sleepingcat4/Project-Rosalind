def max_gc(lines):
    best_id, best_gc = "", -1.0
    cur_id, gc, total = "", 0, 0 
    for raw in lines:
        line = raw.strip()
        if not line: # if line is empty after stripping naked
            continue
        if line.startswith(">"):
            if total:
                ratio = gc / total 
                if ratio > best_gc:
                    best_id, best_gc = cur_id, ratio 
            cur_id = line[1:]
            gc = total = 0 
        else:
            gc += line.count("G") + line.count("C")
            total += len(line)
    if total:
        ratio = gc / total 
        if ratio > best_gc:
            best_id, best_gc = cur_id, ratio 
    return best_id, best_gc * 100.0

with open("rosalind_gc.txt", "r", encoding="ascii") as f:
    best_id, best_gc = max_gc(f)
    
print(best_id)
print(f"{best_gc:.6f}")