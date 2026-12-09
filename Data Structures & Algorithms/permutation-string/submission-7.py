class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count1 = defaultdict(int)

        for i in range(len(s1)):
            count1[s1[i]] += 1
        
        permutation_length = len(count1)

        for i in range(len(s2)):
            count2 = defaultdict(int)
            l = 0
            for j in range(i,len(s2)):
                count2[s2[j]] += 1
                if (count1[s2[j]] < count2[s2[j]]):
                    break
                elif (count1[s2[j]] == count2[s2[j]]):
                    l += 1
                if (permutation_length == l):
                    return True
        
        return False