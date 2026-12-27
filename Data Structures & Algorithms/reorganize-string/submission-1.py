class Solution:
    def reorganizeString(self, s: str) -> str:
        count = Counter(s)

        chars = sorted(count, key=lambda x: count[x], reverse=True)

        if count[chars[0]] > (len(s) + 1) // 2:
            return ""

        res = [""] * len(s)
        i = 0

        for char in chars:
            for _ in range(count[char]):
                if i >= len(s):
                    i = 1

                res[i] = char
                i += 2

        return "".join(res)