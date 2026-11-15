def calculate_discount(price, discount_percent):
    if price < 0 or discount_percent < 0 or discount_percent > 100:
        raise ValueError("Некоректні аргументи")

    final_price = price - (price * discount_percent / 100)

    if final_price.is_integer():
        return int(final_price)

    return final_price


result = calculate_discount(200.0, 15.0)
print(f"Вивід: {result}")

assert result == 170, f"Очікувалося 170, а отримано {result}"
print("автотести пройшли успішно")
