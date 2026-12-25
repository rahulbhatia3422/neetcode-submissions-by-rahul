class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:

        score = [0] * (n + 1)

        for u, v in trust:
            score[u] -= 1
            score[v] += 1

        for person in range(1, n + 1):
            if score[person] == n - 1:
                return person

        return -1