class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            seen = set()
            for unit in row:
                if unit == ".":
                    continue
                elif unit in seen:
                    return False
                else:
                    seen.add(unit)
        
        for col_i in range(9):
            seen = set()
            col = [row[col_i] for row in board]
            for unit in col:
                if unit == ".":
                    continue
                elif unit in seen:
                    return False
                else:
                    seen.add(unit)

        for cell_i in range(9):
            cell_r, cell_c = cell_i // 3, cell_i % 3
            seen = set()
            for i in range(9):
                r, c = i // 3 + 3 * cell_r, i % 3 + 3 * cell_c
                unit = board[r][c]
                if unit == ".":
                    continue
                elif unit in seen:
                    return False
                else:
                    seen.add(unit)


        return True