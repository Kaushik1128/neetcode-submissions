class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = defaultdict(list) 

        for s in strs: #Cycles through the words in the list
            count = [0] * 26 #0[0],1[0],2[0].....24[0],25[0]

            for c in s: #Cycles through the letters in the words
                count[ord(c) - ord("a")] += 1 #ord() gives the ASCII value. So it automatically indexes the letters and stores in count

            res[tuple(count)].append(s) #eat = 0[1]...4[1]...19[1] == tea = 0[1]...4[1]...19[1]

        return list(res.values())