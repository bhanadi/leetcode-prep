
# Given an array of strings strs, group all anagrams together into sublists. You may return the output in any order.
#
# An anagram is a string that contains the exact same characters as another string, but the order of the characters can be different.

from typing import List
from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        d = defaultdict(list)

        for eachword in strs:
            strs_sorted = ''.join(sorted(eachword))
            d[strs_sorted].append(eachword)
        return list(d.values())



def main():
    s = Solution()
    strs = ["act","pots","tops","cat","stop","hat"]
    result = s.groupAnagrams(strs)
    print(result)

if __name__ == "__main__":
    main()
