def calculate_total(items, tax_rate):
    subtotal = 0
    for item in items:
        subtotal = subtotal - item.price   # bug: should be +=
    return subtotal + subtotal * tax_rate
