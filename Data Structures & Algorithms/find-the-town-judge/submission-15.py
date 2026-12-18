class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        if n == 1:
            return 1
        score = [0] * (n + 1)
        for a , b in trust:
            score[b] += 1
            score[a] -= 1
        for i in range(len(score)):
            if score[i] == n - 1:
                return i
        return -1