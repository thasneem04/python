n = "madam"
is_palindrome = True
length = len(n)
for i in range(length//2):
    if n[i] != n[length - 1 - i]:
        is_palindrome = False
        break
if is_palindrome:
    print(f"{n} is a palindrome")
else:
    print(f"{n} is not a palindrome")        