n = 1
while (n < 100) :
    print(n)
    n += n
class Solution:
    def rob(self, nums: list[int]) -> int:
        houses = [0] * len(nums)
        houses[0] = nums[0]
        for i in range(1, len(nums)) :
            houses[i] = max(houses[i-1], houses[i-2] + nums[i])
        return houses[len(nums) - 1]

