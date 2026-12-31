import sys
input = sys.stdin.readline

n, m = map(int, input().split())

bag = [i for i in range(n + 1)]

def find_parents(x):
    root = x
    
    while root != bag[root]:
        root = bag[root]
    while x != root:
        bag[x], x = root, bag[x]

    return root

for _ in range(m):
    c, a, b = map(int, input().split())
    a = find_parents(a)
    b = find_parents(b)

    if c == 0:
        bag[a] = b
    else:
        if a == b:
            print("YES")
        else:
            print("NO")
