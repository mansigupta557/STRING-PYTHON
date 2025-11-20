A = input()
A = A + A
A = ''.join([ch for ch in A if not ch.isupper()])
res = ""
for ch in A:
    if ch in "aeiou":
        res += "#"
    else:
        res += ch
print(res)