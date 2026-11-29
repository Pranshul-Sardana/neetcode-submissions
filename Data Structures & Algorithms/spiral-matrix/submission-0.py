class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        
        # Get rows and cols
        #rows, cols = len(matrix), len(matrix[0])

        # Initiate a global return
        res = []

        # Initialize boarders (l, r, t, b)
        l, r, t, b = 0, len(matrix[0]), 0, len(matrix)
        #print(l, r, t, b)

        while True:
            # for item in matrix[t][l:r]:
            for i in range(l,r):
                # append to global
                #print(t,i)
                res.append(matrix[t][i])
            # Increment t
            #if boarders overlap (t == b): break
            t += 1
            if t == b: break
            #print(matrix[t:b][r-1])

            for i in range(t,b):
            #for item in :
                #, append to global
                res.append(matrix[i][r-1])
            # Decrement r
            r -= 1
            # if boarders overlap (l == r): break
            if l == r: break

            for i in range(r-1,l-1,-1):
            #for item in matrix[b-1][r:l-1]:
                #, append to global
                #print(b-1, i)
                res.append(matrix[b-1][i])
            # Decrement b
            b -= 1
            # if boarders overlap (t == b): break
            if t == b: break

            for i in range(b-1,t-1,-1):
            #for item in matrix[b:t-1][l]:
                #, append to global
                res.append(matrix[i][l])
            # Increment l
            l += 1
            # if boarders overlap (l == r): break
            if l == r: break

        # Return global
        return res

            





#boarders are not overlapping (l<r and t < b)