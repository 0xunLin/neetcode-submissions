class Solution:
    def isValid(self, s: str) -> bool:
        new = []
        for char in s:
            match char:
                case '(':
                    new.append(')')
                case '[':
                    new.append(']')
                case '{':
                    new.append('}')
                case ')' | ']' | '}':
                    if not new or new.pop()!=char:
                        return False
                case _:
                    pass
        return not new
                    