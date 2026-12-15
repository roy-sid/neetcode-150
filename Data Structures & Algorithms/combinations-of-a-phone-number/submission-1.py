class Solution:
    def helper(self, n:int, digits: str, idx: int, digitsToChar: dict[str, str], diary: List[str], choices: List[str]):
        if idx == n:
            choices.append("".join(diary))
            return

        for i in range(len(digitsToChar[digits[idx]])):
            diary.append(digitsToChar[digits[idx]][i])
            self.helper(n,digits, idx+1, digitsToChar, diary, choices)
            diary.pop()



    def letterCombinations(self, digits: str) -> list[str]:
        n = len(digits)
        choices = []
        diary = []
        digitsToChar = {
            "2" : "abc",
            "3" : "def",
            "4" : "ghi",
            "5" : "jkl",
            "6" : "mno",
            "7" : "pqrs",
            "8" : "tuv",
            "9" : "wxyz"
        }
        if digits:
            self.helper(n,digits, 0, digitsToChar, diary, choices)
        return choices

            

        