class Solution:
    def hammingWeight(self, n: int) -> int:
        transformed = bin(n)
        total = 0
        for i in transformed:
            if i == "1":
                total += 1
        
        return total

        