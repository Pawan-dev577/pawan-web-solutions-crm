from collections import deque

def oranges_rotting(grid):
    rows = len(grid)
    cols = len(grid[0])
    queue = deque()
    fresh_count = 0

    # Step 1: पहले से सड़े संतरों को Queue में डालो और ताज़े संतरे गिन लो
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c))
            elif grid[r][c] == 1:
                fresh_count += 1

    # अगर शुरुआत में ही कोई ताज़ा संतरा नहीं है, तो 0 मिनट लगेंगे
    if fresh_count == 0:
        return 0

    minutes = 0
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # ऊपर, नीचे, बाएँ, दाएँ

    # Step 2: हर मिनट (लेवल-बाय-लेवल) सड़न फैलाओ
    while queue and fresh_count > 0:
        minutes += 1
        
        for _ in range(len(queue)):
            r, c = queue.popleft()
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                
                # अगर पड़ोसी ग्रिड के अंदर है और ताज़ा संतरा (1) है
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2       # इसे भी सड़ा दो
                    fresh_count -= 1       # ताज़े संतरों की गिनती घटाओ
                    queue.append((nr, nc)) # अगले मिनट में यह भी दूसरों को सड़ाएगा

    # Step 3: अगर सारे ताज़े संतरे सड़ गए तो minutes लौटाओ, वरना -1
    return minutes if fresh_count == 0 else -1

# Test Case 1 (Expected: 4)
basket1 = [
    [2, 1, 1],
    [1, 1, 0],
    [0, 1, 1]
]

# Test Case 2 (Expected: -1 -> नीचे बाएँ कोने का '1' कभी नहीं सड़ पाएगा)
basket2 = [
    [2, 1, 1],
    [0, 1, 1],
    [1, 0, 1]
]

print("Minutes for Basket 1:", oranges_rotting(basket1))
print("Minutes for Basket 2:", oranges_rotting(basket2))