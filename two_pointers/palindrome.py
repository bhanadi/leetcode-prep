class Solution:
    def isPalindrome(self, s: str) -> bool:
        liststack = []

        for eachchr in s:
            if eachchr.isalnum():
                liststack.append(eachchr)

        return liststack[::1] == liststack[::-1]



def main():

    s = Solution()

    result  = s.isPalindrome("tab a cat")
    print(f"{result}")

if __name__ == "__main__":
    main()

