class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        open_count = 0
        count = 0
        for i in s:
            if i == '(':
                open_count += 1
            else:
                if open_count > 0:
                    open_count -= 1
                else:
                    count += 1
        return count + open_count

        