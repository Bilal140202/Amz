def dynamic_price(current_price, competitor_prices, min_price, max_price):
    if not competitor_prices:
        return current_price

    lowest = min(competitor_prices)

    if lowest < current_price:
        new_price = max(lowest - 1, min_price)
    else:
        new_price = min(current_price + 1, max_price)

    return round(new_price, 2)
