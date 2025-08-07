def first_non_repeating_char(s):
    for char in s:
        if s.count(char) == 1:
            return char
    return None

print("Input: Hello")
print("Output:", first_non_repeating_char("Hello"))

print("Input: Swiss")
print("Output:", first_non_repeating_char("Swiss"))
