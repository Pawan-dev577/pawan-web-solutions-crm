def max_stock_profit(prices):
    min_price = float('inf')
    max_profit = 0

    for price in prices:
        # Sabse sasti kharid keemat track karo
        if price < min_price:
            min_price = price
        # Aaj bechne par milne wala munafa check karo
        elif price - min_price > max_profit:
            max_profit = price - min_price

    return max_profit


# Test Cases
print("Test 1:", max_stock_profit([7, 1, 5, 3, 6, 4]))
print("Test 2:", max_stock_profit([7, 6, 4, 3, 1]))
print("Test 3:", max_stock_profit([2, 4, 1, 7]))