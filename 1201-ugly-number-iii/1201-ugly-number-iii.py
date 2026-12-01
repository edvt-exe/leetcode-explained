class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = math.lcm(a, b)
        ac = math.lcm(a, c)
        bc = math.lcm(b, c)
        abc = math.lcm(ab, c)
        
        left, right = 1, 2 * 10**9
        while left < right:
            mid = (left + right) // 2
            count = (
                mid // a + mid // b + mid // c
                - mid // ab - mid // ac - mid // bc
                + mid // abc
            )
            if count >= n:
                right = mid
            else:
                left = mid + 1
                
        return left