def climb_stairs(n):
    if n <= 2:
        return n

    two_steps_before = 1  # 1st seedhi tak ke tareeke
    one_step_before = 2   # 2nd seedhi tak ke tareeke

    for _ in range(3, n + 1):
        current = one_step_before + two_steps_before
        two_steps_before = one_step_before
        one_step_before = current

    return one_step_before


# Test Cases
print("Test 1 (n=2):", climb_stairs(2))
print("Test 2 (n=3):", climb_stairs(3))
print("Test 3 (n=5):", climb_stairs(5))
print("Test 4 (n=10):", climb_stairs(10))