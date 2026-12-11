class Solution:
    def isValid(self, s: str) -> bool:
        
        lookup = {")": "(", "}": "{", "]": "["}
        stack = []

        for item in s:
            if item in lookup.values():
                stack.append(item)
            else:
                if len(stack) == 0 or lookup[item] != stack.pop():
                    return False

        if len(stack) != 0:
            return False

        return True