class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)

        for r in range(9):
            for c in range(9):
                cell = board[r][c]

                if cell == ".":
                    continue
                
                box_key = (r // 3, c // 3)

                if (cell in rows[r]
                    or cell in cols[c]
                    or cell in boxes[box_key]):
                    return False
                
                rows[r].add(cell)
                cols[c].add(cell)
                boxes[box_key].add(cell)
        
        return True