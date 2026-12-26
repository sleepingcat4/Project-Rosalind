def rabbits(n: int, k: int) -> int:
    if n <= 2:
        return 1 # we only ahve one rabbit and no prod before 2 months elapsed
    prev2, prev1 = 1, 1
    for _ in range(3, n + 1):
        prev2, prev1 = prev1, prev1 + k * prev2 
    return prev1 

with open("rosalind_fib.txt", "r", encoding="ascii") as f:
    n, k = map(int, f.read().split())
    fib = rabbits(n, k)
    
print(fib)