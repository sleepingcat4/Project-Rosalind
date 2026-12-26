class SquareSum:
    def calculate(self, limit):
        n = (limit + 1) // 2
        return n * (4 * n ** 2 -1) // 3
    
if __name__ == "__main__":
    print(SquareSum().calculate(225000))