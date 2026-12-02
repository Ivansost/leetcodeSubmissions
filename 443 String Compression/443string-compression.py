class Solution:
    def compress(self, chars: list[str]) -> int:
        
        res = []
        new = []
        count = 0
        nex = ''

        q = deque(chars)

        while q:
            cur = q.popleft()

            if len(res) == 0:
                nex = cur
                res.append(nex)

            else:
                if cur != nex:
                    count = len(res)
                    res.clear()
                    new.append(nex)
                    nex = cur
                    res.append(nex)

                    if count > 1:
                        new.append(str(count))

                        count = 0

                else:
                    nex = cur
                    res.append(nex)

            if not q:
                new.append(nex)
                if len(res) > 1:
                    new.append(str(len(res)))
        
        s = "".join(new)
        chars.clear()
        chars.extend(s)
        return len(s)
                    
