def max_profit_streak(weekly_pnl: list[int]) -> int:
    best_profit = weekly_pnl[0]
    current_profit = 0

    for amount in weekly_pnl:
        current_profit += amount
        if current_profit > best_profit:
            best_profit = current_profit
        # Agar total minus mein chala gaya, to reset karke nayi shuruat karo
        if current_profit < 0:
            current_profit = 0

    return best_profit


# Interview Test Case
pnl_history = [-2000, 5000, -1000, 8000, -3000, 4000, -9000, 6000]

top_streak = max_profit_streak(pnl_history)
print(f"Weekly Profit/Loss: {pnl_history}")
print(f"Best Continuous Profit Streak: ₹{top_streak}")