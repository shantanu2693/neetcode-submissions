class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen = set()
        
        #Checking rows:
        for i in range(len(board)):
            seen.clear()
            for j in range(len(board[i])):
                cell_value = board[i][j]
                if (cell_value == '.'):
                    continue
                else:
                    if (cell_value in seen):
                        return False
                    else:
                        seen.add(cell_value)

        #Checking columns:
        for i in range(len(board)):
            seen.clear()
            for j in range(len(board[i])):
                cell_value = board[j][i]
                if (cell_value == '.'):
                    continue
                else:
                    if (cell_value in seen):
                        return False
                    else:
                        seen.add(cell_value)

        #Checking 3x3 sub-boxes:
        for l in range(0,7,3):
            for k in range(0,7,3):
                seen.clear()
                for i in range(0,3):
                    for j in range(0,3):
                        cell_value = board[i+k][j+l]
                        if (cell_value == '.'):
                            continue
                        else:
                            if (cell_value in seen):
                                return False
                            else:
                                seen.add(cell_value)

        return True
            
