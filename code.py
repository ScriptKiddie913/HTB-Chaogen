from itertools import permutations

def parse_rule(s):
    parts = s.strip().split("/")
    d = {}
    for p in parts:
        d[p[0]] = set(map(int, p[1:])) if len(p) > 1 else set()
    return d["B"], d["S"], d["M"], d["V"]

def quadrant(i, j, n):
    h = n // 2
    if i < h and j < h:
        return 0   # TL
    if i < h and j >= h:
        return 1   # TR
    if i >= h and j < h:
        return 2   # BL
    return 3       # BR

def step(grid, rules_for_quad):
    n = len(grid)
    new = [[0] * n for _ in range(n)]
    virus_triggers = []

    dirs = [(-1,-1), (-1,0), (-1,1),
            (0,-1),           (0,1),
            (1,-1),  (1,0),   (1,1)]

    counts = [[0] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            c = 0
            for di, dj in dirs:
                ni = (i + di) % n
                nj = (j + dj) % n
                if grid[ni][nj] != 0:
                    c += 1
            counts[i][j] = c

    for i in range(n):
        for j in range(n):
            q = quadrant(i, j, n)
            B, S, M, V = rules_for_quad[q]
            val = grid[i][j]
            cnt = counts[i][j]

            if val == 0:
                new[i][j] = 1 if cnt in B else 0

            elif val == 1:
                if cnt in M:
                    new[i][j] = 2
                elif cnt in S:
                    new[i][j] = 1
                else:
                    new[i][j] = 0

            else:  # val == 2
                if cnt in M or cnt in S:
                    new[i][j] = 2
                else:
                    new[i][j] = 0

                if cnt in V:
                    virus_triggers.append((i, j))

    # Virus effects after normal update, no chaining
    for i, j in virus_triggers:
        top = (i - 1) % n
        bot = (i + 1) % n
        new[top][j] = max(0, new[top][j] - 1)
        new[bot][j] = max(0, new[bot][j] - 1)

    return new

def simulate(grid, rules_for_quad, generations):
    for _ in range(generations):
        grid = step(grid, rules_for_quad)
    return grid

def main():
    n = int(input().strip())

    initial = [list(map(int, input().strip())) for _ in range(n)]

    rules = [parse_rule(input().strip()) for _ in range(4)]

    snapshot3 = [list(map(int, input().strip())) for _ in range(n)]

    T = int(input().strip())

    correct_mapping = None

    for perm in permutations(range(4)):
        rules_for_quad = [rules[idx] for idx in perm]
        test = simulate([row[:] for row in initial], rules_for_quad, 3)

        if test == snapshot3:
            correct_mapping = rules_for_quad
            break

    final = simulate([row[:] for row in initial], correct_mapping, T)

    for row in final:
        print("".join(map(str, row)))

if __name__ == "__main__":
    main()
