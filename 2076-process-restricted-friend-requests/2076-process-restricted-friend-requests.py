class Solution(object):
    def friendRequests(self, n, restrictions, requests):
        parent = list(range(n))
        size = [1] * n
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        result = []
        for u, v in requests:
            ru, rv = find(u), find(v)
            if ru == rv:
                result.append(True)
                continue
            ok = True
            for x, y in restrictions:
                rx, ry = find(x), find(y)
                if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                    ok = False
                    break
            if ok:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
            result.append(ok)
        return result