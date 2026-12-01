class Solution:
    def nthUglyNumber(self, n, a, b, c):
        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x

        def lcm(x, y):
            return x * y // gcd(x, y)

        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)

        left, right = 1, 2000000000

        while left < right:
            mid = (left + right) // 2

            count = mid//a + mid//b + mid//c - mid//ab - mid//ac - mid//bc + mid//abc

            if count >= n:
                right = mid
            else:
                left = mid + 1

        return left