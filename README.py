# Problem-1950B---Upscaling
for _ in range(int(input())):
    n = int(input())
    lst = []
    for i in range(n):
        row = []
        for j in range(n):
            if (i + j) % 2 == 0:
                row.append("##")
            else:
                row.append("..")
        lst.append(row)
        lst.append(row)
    for r in lst:
        print("".join(r))
