from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        r = defaultdict(set)
        c = defaultdict(set)
        g = defaultdict(set)

        # print(r)
        # print(c)
        # print(g)

        for i in range(9):
            for j in range(9):
                if board[i][j] == '.':
                    continue
                
                # print(int(board[i][j]))
                n = int(board[i][j])
                if n in r[i] or n in c[j] or n in g[(i // 3, j // 3)]:
                    return False
                r[i].add(n)
                c[j].add(n)
                g[(i // 3, j // 3)].add(n)

        return True