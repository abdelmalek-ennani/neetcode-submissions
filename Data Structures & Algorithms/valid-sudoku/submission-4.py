class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check rows
        for row in board:
            tmp = [i for i in row if i != "."]
            if len(set(tmp)) != len(tmp):
                return False

        # check column       
        for i in range(0,9):
            tmp = []
            for j in range(0,9):
                if board[j][i] == ".":
                    continue

                if board[j][i] in tmp:
                    return False

                tmp.append(board[j][i])

        
        # check inner boxes 3*3
        for row in range(0,9,3):
            for col in range(0,9,3):
                tmp = []
                for i in range(3):
                    for j in range(3):
                        value = board[row + i][col + j]

                        if value == ".":
                            continue
                        
                        if value in tmp:
                            return False

                        tmp.append(value)

        

        return True
