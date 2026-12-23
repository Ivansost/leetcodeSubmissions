class Solution:
    def validIPAddress(self, queryIP: str) -> str:

        hexSet = set("0123456789abcdefABCDEF")

        parts = queryIP.split(".")

        if len(parts) == 4:
            for i in parts:
                if not i.isdigit():
                    return "Neither"

                num = int(i)

                if len(i) > 1 and i[0] == "0":
                    return "Neither"

                if not (0 <= num <= 255):
                    return "Neither"

            return "IPv4"

        else:
            parts = queryIP.split(":")

            if len(parts) == 8:
                for i in parts:
                    if not (1 <= len(i) <= 4):
                        return "Neither"

                    for char in i:
                        if char not in hexSet:
                            return "Neither"

                return "IPv6"

            else:
                return "Neither"