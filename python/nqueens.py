
def solve(n: int) -> int:
    cols = [False]*n
    diag1 = [False]*(2*n)
    diag2 = [False]*(2*n)
    count = 0

    def dfs(r: int):
        nonlocal count
        if r == n:
            count += 1
            return
        for c in range(n):
            d1 = r + c
            d2 = r - c + n
            if cols[c] or diag1[d1] or diag2[d2]:
                continue
            cols[c] = diag1[d1] = diag2[d2] = True
            dfs(r+1)
            cols[c] = diag1[d1] = diag2[d2] = False

    dfs(0)
    return count

if __name__ == "__main__":
    import sys
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    print(f"N-Queens solutions for n={n}: {solve(n)}")
