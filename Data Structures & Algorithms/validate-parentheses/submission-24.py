class Solution:
    def isValid(self, s: str) -> bool:
        answer = {
            ")":"(",
            "}":"{",
            "]":"["
        }

        stack = []

        for bracket in s:
            if bracket in answer:
                # Kalau ganjil / stack kosong
                if len(stack) == 0:
                    return False

                print(bracket)
                # closing bracket
                top = stack.pop() # dapet yang paling atas
                print(top)

                if top != answer.get(bracket): # kalau beda
                    return False

                # Kalau sama, gk usah append, dan udah pop juga
            else:
                # opening bracket
                stack.append(bracket)

        # kalau masih ada yang sisa
        if len(stack) != 0:
            return False
        else:
            return True