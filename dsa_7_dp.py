def count_installment_ways(n: int) -> int:
    if n <= 2:
        return n

    # Pichle do steps ke results yaad rakho (Dynamic Programming)
    one_step_before = 2  # n = 2 ke liye
    two_steps_before = 1 # n = 1 ke liye

    for _ in range(3, n + 1):
        current_ways = one_step_before + two_steps_before
        two_steps_before = one_step_before
        one_step_before = current_ways

    return one_step_before


# Interview Test Cases
for amount in [3, 5, 10]:
    print(f"₹{amount}k collect karne ke total tarike (1k ya 2k kist mein): {count_installment_ways(amount)}")