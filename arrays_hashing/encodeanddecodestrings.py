
from typing import List

class Solution:

    def encode(self, strs: List[str]) -> str:

        encoded_string = ''

        for eachword in strs:
            encoded_string += str(len(eachword)) + '#' + eachword
        return encoded_string

    def decode(self, s: str) -> List[str]:

        l = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j = j+1
            length = int(s[i:j])
            l.append(s[j+1: j+1+length])
            i = j+1+length
        return l


def main():
    s = Solution()
    input = ["neet","code","love","you"]
    encoded_string = s.encode(input)
    result = s.decode(encoded_string)
    print(result)

if __name__ == "__main__":
    main()





