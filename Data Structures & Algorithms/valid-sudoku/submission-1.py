class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # Validate rows
        for row in board:
            seen = set()
            for cell in row:
                if cell == ".":
                    continue
                if cell in seen:
                    return False
                seen.add(cell)
        
        # Validate columns
        for col in range(9):
            seen = set()
            for row in board:
                cell = row[col]
                if cell == ".":
                    continue
                if cell in seen:
                    return False
                seen.add(cell)
        
        # Validate 3x3 sub-boxes
        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                seen = set()
                for r in range(box_row, box_row + 3):
                    for c in range(box_col, box_col + 3):
                        cell = board[r][c]
                        if cell == ".":
                            continue
                        if cell in seen:
                            return False
                        seen.add(cell)
        
        return True