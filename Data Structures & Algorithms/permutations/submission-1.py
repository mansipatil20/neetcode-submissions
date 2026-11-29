class Solution:
    def permute(self, nums):
        result = []
        path = []

        def backtrack():
            if len(path) == len(nums):  # path is complete
                result.append(path[:])  # append a copy
                return

            for x in nums:
                if x in path:  # skip numbers already used
                    continue

                path.append(x)
                backtrack()
                path.pop()  # undo

        backtrack()
        return result
