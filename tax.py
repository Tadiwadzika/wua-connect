def calculate_tax(amount):
    """Calculate 15% tax on a given amount."""
    if not isinstance(amount, (int, float)):
        raise TypeError("Amount must be a number")
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    return round(amount * 0.15, 2)