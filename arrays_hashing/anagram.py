# Valid Anagram
# Given two strings s and t, return true if the two strings are anagrams of each other, otherwise return false.
#
# An anagram is a string that contains the exact same characters as another string, but the order of the characters can be different.

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        s_sorted = sorted(s)
        t_sorted = sorted(t)
        return s_sorted == t_sorted

def main():
    solution = Solution()

    # Test case 1: Basic anagram
    s1, t1 = "anagram", "nagaram"
    print(f"Test 1: s='{s1}', t='{t1}' -> {solution.isAnagram(s1, t1)}")  # Expected: True

    # Test case 2: Not an anagram
    s2, t2 = "rat", "car"
    print(f"Test 2: s='{s2}', t='{t2}' -> {solution.isAnagram(s2, t2)}")  # Expected: False

    # Test case 3: Different lengths
    s3, t3 = "a", "ab"
    print(f"Test 3: s='{s3}', t='{t3}' -> {solution.isAnagram(s3, t3)}")  # Expected: False

    # Test case 4: Empty strings
    s4, t4 = "", ""
    print(f"Test 4: s='{s4}', t='{t4}' -> {solution.isAnagram(s4, t4)}")  # Expected: True

    # Test case 5: Single character
    s5, t5 = "a", "a"
    print(f"Test 5: s='{s5}', t='{t5}' -> {solution.isAnagram(s5, t5)}")  # Expected: True


if __name__ == "__main__":
    main()
