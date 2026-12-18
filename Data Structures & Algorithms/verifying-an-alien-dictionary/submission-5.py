class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        idx = {}
        for i in range(len(order)):
            idx[order[i]] = i
        for i in range(1 , len(words)):
            j = i - 1
            word1 = words[j]
            word2 = words[i]
            for k in range(len(word1)):
                if k == len(word2):
                    return False
                if idx[word1[k]] < idx[word2[k]]:
                    break
                if idx[word1[k]] > idx[word2[k]]:
                    return False
        return True