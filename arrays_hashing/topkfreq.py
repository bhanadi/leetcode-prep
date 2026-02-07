# Given an integer array nums and an integer k, return the k most frequent elements within the array.
#
# The test cases are generated such that the answer is always unique.
#
# You may return the output in any order.
#

from typing import List
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1

        print(freq)

        freq_sorted = sorted(freq.items(), key=lambda x: x[1], reverse=True)

        print(freq_sorted)

        result = [num for num, frequency in freq_sorted[:k]]

        return result



def main():
    s = Solution()
    nums = [2,2,2,2,4,5,5,5]
    k = 2
    r = s.topKFrequent(nums,k)

    print(r)


if __name__ == main():
    main()
