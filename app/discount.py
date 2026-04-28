def apply_discount(amount, code):
    """
    Applies a discount code to a purchase amount.
    
    Codes:
    - PROMO10: 10% discount
    - PROMO20: 20% discount
    - TOTAL100: 100% discount
    
    Raises:
    - ValueError: If amount is negative or code is invalid.
    """
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    
    discounts = {
        "PROMO10": 0.10,
        "PROMO20": 0.20,
        "TOTAL100": 1.00,
        "": 0.00
    }
    
    if code not in discounts:
        raise ValueError("Invalid discount code")
    
    discount_percentage = discounts[code]
    discount_amount = amount * discount_percentage
    return amount - discount_amount
