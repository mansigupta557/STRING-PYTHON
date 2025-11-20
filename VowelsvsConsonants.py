t = int(input())
for i in range(t):
    s = input()
    vowels = "aeiouAEIOU"
    v = 0
    c = 0
    for ch in s:
        if ch.isalpha():
            if ch in vowels:
                v += 1
            else:
                c += 1
    print(v, c)