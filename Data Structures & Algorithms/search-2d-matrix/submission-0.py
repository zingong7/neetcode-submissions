class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rm = len(matrix) - 1
        rn = len(matrix[0]) - 1
        lm = 0
        ln = 0
        while lm <= rm:
            midm = lm - (lm - rm) //2
            if matrix[midm][0] <= target <= matrix[midm][-1]:
                while ln <= rn:
                    midn = ln - (ln - rn)//2
                    if matrix[midm][midn] == target:
                        return True
                    elif matrix[midm][midn] > target:
                        rn = midn - 1
                    else:
                        ln = midn + 1
                return False
            elif  matrix[midm][0] > target:
                rm = midm - 1
            else:
                lm = midm + 1
        
        return False


                 



        