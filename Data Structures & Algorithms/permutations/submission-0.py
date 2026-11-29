class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return [[]]
        result = []
        for i in nums:
            subList = []
            for j in nums:
                if j == i:
                    continue
                subList.append(j)
            subPerms = self.permute(subList)
            for p in subPerms:
                result.append([i] + p)
        return result
        