class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for i in range(len(nums)):
            l = i+1
            r = len(nums)-1

            if i>0 and nums[i] == nums[i-1]:
                continue

            while l<r:
                val = nums[i]
                sum = val + nums[l] + nums[r]

                while i>0 and val == nums[i-1]:
                    l = l + 1

                if sum < 0:
                    l = l + 1

                elif sum > 0:
                    r = r - 1

                else:
                    res.append([nums[i],nums[l],nums[r]])
                    l = l + 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1


        return res