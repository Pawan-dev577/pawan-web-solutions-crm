def num_islands(grid):
    if not grid:
        return 0

    rows, cols = len(grid), len(grid[0])
    islands = 0

    def dfs(r, c):
        # Agar grid ke bahar chale gaye ya paani ('0') mil gaya toh ruk jao
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == "0":
            return

        # Is zameen ('1') ko visited mark karne ke liye '0' bana do
        grid[r][c] = "0"

        # Charon dishaon (Up, Down, Left, Right) mein judi zameen dhundho
        dfs(r - 1, c)
        dfs(r + 1, c)
        dfs(r, c - 1)
        dfs(r, c + 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                islands += 1
                dfs(r, c)

    return islands


# Test Case 1: 3 Islands
map1 = [
    ["1", "1", "0", "0"],
    ["1", "1", "0", "0"],
    ["0", "0", "1", "0"],
    ["0", "0", "0", "1"]
]
print("Test 1 Islands:", num_islands(map1))

# Test Case 2: 1 Big Island
map2 = [
    ["1", "1", "1"],
    ["0", "1", "0"],
    ["1", "1", "1"]
]
print("Test 2 Islands:", num_islands(map2))