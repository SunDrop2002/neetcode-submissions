class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # checking each row
        for row in range(9): 
            check = set()
            for col in range(9):
                num = board[row][col]
                if num == ".":
                    continue
                if num in check: 
                    return False
                check.add(num) 
        
        # checking each colum
        for col in range(9):
            check = set()
            for row in range(9):
                num = board[row][col]
                if num == ".":
                    continue
                if num in check:
                    return False
                check.add(num)

        # checking each box 
        for box_row in range(0,9,3):
            for box_col in range(0,9,3):
                check = set()
                for row in range(box_row, box_row + 3):
                    for col in range(box_col, box_col + 3):
                        num = board[row][col]
                        if num == ".":
                            continue
                        if num in check:
                            return False
                        
                        check.add(num)
            


        return True
