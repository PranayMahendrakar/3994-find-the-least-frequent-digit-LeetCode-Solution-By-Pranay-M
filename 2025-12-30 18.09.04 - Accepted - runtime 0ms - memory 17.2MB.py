class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        s = str(n)
        count = {}
        for c in s:
            count[c] = count.get(c, 0) + 1
        
        min_freq = min(count.values())
        for d in '0123456789':
            if d in count and count[d] == min_freq:
                return int(d)
        return -1