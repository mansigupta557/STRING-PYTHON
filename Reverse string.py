A = input()
words = A.split()
for w in words:
    print(w[::-1], end=" ")