class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = 9
        rows = [set() for _ in range(n)]
        cols = [set() for _ in range(n)]
        cube = [set() for _ in range(n)]

        for i in range(n):
            for j in range(n):
                if board[i][j] != ".":
                    cube_pos = (i // 3) * 3 + (j // 3)
                    curr_val = board[i][j]
                    if curr_val in rows[i] or curr_val in cols[j] or curr_val in cube[cube_pos]:
                        return False
                    else:
                        rows[i].add(curr_val)
                        cols[j].add(curr_val)
                        cube[cube_pos].add(curr_val)
        return True
                