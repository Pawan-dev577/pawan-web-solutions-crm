def num_islands(grid):
    if not grid:
        return 0

    rows = len(grid)
    cols = len(grid[0])
    islands = 0

    # DFS फ़ंक्शन जो जुड़े हुए पूरे टापू को '0' बनाकर डुबो देगा
    def dfs(r, c):
        # 1. अगर हम नक्शे की सीमा से बाहर चले गए, या यहाँ पानी ('0') है -> रुक जाओ
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == "0":
            return

        # 2. इस ज़मीन को '0' (पानी) बना दो ताकि दोबारा न गिना जाए
        grid[r][c] = "0"

        # 3. चारों दिशाओं (ऊपर, नीचे, बाएँ, दाएँ) में फैली ज़मीन को भी डुबो दो
        dfs(r - 1, c)  # ऊपर
        dfs(r + 1, c)  # नीचे
        dfs(r, c - 1)  # बाएँ
        dfs(r, c + 1)  # दाएँ

    # पूरे नक्शे (Grid) को स्कैन करो
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                islands += 1  # नया टापू मिला!
                dfs(r, c)     # इससे जुड़ी सारी ज़मीन को '0' कर दो

    return islands

# Test Case 1 (Expected: 3)
grid1 = [
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"]
]

# Test Case 2 (Expected: 1 - सब आपस में जुड़े हैं)
grid2 = [
    ["1", "1", "1", "1", "0"],
    ["1", "1", "0", "1", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "0", "0", "0"]
]

print("Number of Islands in Grid 1:", num_islands(grid1))
print("Number of Islands in Grid 2:", num_islands(grid2))