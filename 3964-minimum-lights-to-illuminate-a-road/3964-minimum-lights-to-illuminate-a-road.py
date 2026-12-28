class Solution:
    def minLights(self, a):

        n = len(a)

        pf = [0] * n
        sf = [0] * n

        mx = -10**8

      
        for i in range(n):

            if a[i]:
                mx = max(mx, i + a[i])

            if i > mx:
                mx = -10**8

            pf[i] = mx

        mx = 10**8

        
        for i in range(n - 1, -1, -1):

            if a[i]:
                mx = min(mx, i - a[i])

            if i < mx:
                mx = 10**8

            sf[i] = mx

        ans = 0
        i = 0

        while i < n:

          
            if pf[i] == -10**8 and sf[i] == 10**8:

                if (i + 1 < n and
                    pf[i + 1] == -10**8 and
                    sf[i + 1] == 10**8):

                    ans += 1
                    i += 3  # bulb covers i, i+1, i+2

                else:
                    ans += 1
                    i += 1
            else:
                i += 1

        return ans