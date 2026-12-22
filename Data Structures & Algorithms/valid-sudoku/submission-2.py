class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        display_horizontal = {}
        display_vertical = {}
        display_square = {}
        
        for i in range(9):
            display_horizontal[i] = {}
            display_vertical[i] = {}

            for j in range(9):
                nh = board[i][j]
                nv = board[j][i]
                square_key = (i // 3, j //3)

        # Checking horizantally if the number exist or not:
                if nh == "." :
                    # Do Nothing
                    pass
                else:
                    if nh in display_horizontal[i]:
                       return False
                    else:
                        display_horizontal[i][nh] = True

        # Checking virtaclly if the number exist or not:
                if nv == "." :
                    # Do Nothing
                    pass
                else:
                    if nv in display_vertical[i]:
                       return False
                    else:
                        display_vertical[i][nv] = True
                
        
        # Checking each square(3x3) if the number exist or not:
                if nh == "." :
                    # Do Nothing
                    pass
                else:
                    if square_key in display_square :
                        if nh in display_square[square_key]:
                            return False
                        else:
                            display_square[square_key][nh] = True
                    else :
                        display_square[square_key] = {}
                        display_square[square_key][nh] = True
        return True
    


        
        