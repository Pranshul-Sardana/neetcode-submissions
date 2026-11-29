class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        # Assign every step a cost to avoid calculating it multiple times
        # The bottom and right edges get a path count of 1 because there is only 1 path

        # Initate a row
        row = [1]*n

        for i in range(m-1):
            # Initiate a new row
            newRow = [1]*n
            # iterate in reverse order
            for j in range(n-2,-1,-1):
                #Update element of the new row: Cost right + Cost bottom
                newRow[j] = newRow[j+1]+row[j]
            # Update row
            row = newRow

        # Return row 
        return row[0]