def shipping_cost(weight):
    if weight <= 0:
        raise ValueError("weight must be positive")
    if weight <= 2:
        return 200
    return 350
