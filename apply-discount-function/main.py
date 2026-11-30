def apply_discount(price, discount):
    if not isinstance(price, (int, float)):
        return 'The price should be a number'
    if not isinstance(discount, (int, float)):
        return 'The discount should be a number'
    if price <= 0:
        return 'The price should be greater than 0'
    if discount < 0 or discount > 100:
        return 'The discount should be between 0 and 100'

    discount_amount = price * discount / 100
    return price - discount_amount


if __name__ == "__main__":
    print(apply_discount(100, 20))
    print(apply_discount(74.5, 20.0))
    print(apply_discount('100', 20))
    print(apply_discount(100, 120))
