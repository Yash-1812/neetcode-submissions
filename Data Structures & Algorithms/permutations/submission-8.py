class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        part = []
        visited = set()
        def backtrack():
            if len(part) == len(nums):
                res.append(part.copy())
                return
            for i in range(len(nums)):
                if i in visited:
                    continue
                part.append(nums[i])
                visited.add(i)
                backtrack()
                part.pop()
                visited.remove(i)
        backtrack()
        return res