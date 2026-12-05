def max_k_days_revenue(daily_earnings: list[int], k: int) -> int:
    if len(daily_earnings) < k:
        return 0

    # Pehle k dino ka sum (Pehli Window)
    window_sum = sum(daily_earnings[:k])
    max_sum = window_sum

    # Window ko ek-ek din aage khiskao: Naya jodo, purana ghatao
    for i in range(k, len(daily_earnings)):
        window_sum = window_sum + daily_earnings[i] - daily_earnings[i - k]
        if window_sum > max_sum:
            max_sum = window_sum

    return max_sum


# Interview Test Case
earnings = [4000, 2000, 8000, 5000, 12000, 3000, 9000]
k = 3

best_streak = max_k_days_revenue(earnings, k)
print(f"Daily Earnings: {earnings}")
print(f"Lagatar {k} dino ki Maximum Kamai: ₹{best_streak}")