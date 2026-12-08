from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        finalAnagram = []
        appendAnagram = []
        n = len(strs)

        used = [False] * n

        if len(strs) == 1:
            return [[strs[0]]]   # fix: must return list of lists
        if len(strs) == 0:
            return []            # ok

        for start in range(len(strs)):
            if used[start]:
                continue

            dictS = {}
            appendAnagram = []
            appendAnagram.append(strs[start])

            used[start] = True

            for i in strs[start]:
                if i in dictS:
                    dictS[i] += 1
                else:
                    dictS[i] = 1

            for second in range(1 + start, len(strs)):
                if used[second]:
                    continue

                dictT = {}

                initStr = strs[start]
                compStr = strs[second]

                if len(initStr) != len(compStr):
                    continue

                for j in compStr:
                    if j in dictT:
                        dictT[j] += 1
                    else:
                        dictT[j] = 1

                if dictS == dictT:
                    appendAnagram.append(compStr)
                    used[second] = True

            finalAnagram.append(appendAnagram)

        return finalAnagram
