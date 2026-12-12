class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        result = []
        max_num = 10**5
        min_num = -10**5
        for i in range(2):
            maxi = max(nums)
            mini = min(nums)

            if abs(maxi)>abs(mini):
                result.append(maxi)
                nums.remove(maxi)
            else:
                result.append(mini)
                nums.remove(mini)
        count = 0
        for i in range(2):
            if result[i]<0:
                count += 1
            else:
                count -= 1
        if count == 0:
            result.append(min_num)
        else:
            result.append(max_num)
        
        prod = 1
        for i in result:
            prod *= i
        return prod