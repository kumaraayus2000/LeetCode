class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        # s1 = len(s)
        # sum1 = 0
        # for x in words:
        #     if x in s:
        #         sum1 = sum1 + len(x)
        #         if sum1== s1:
        #             return True
        #     elif x not in s:
        #         if s1>sum1:
        #             return False
                

        # return False
        word = ""
        for x in words:
            word = word +x
            if word == s:
                return True
            if len(word)>len(s):
                return False

        return False
            