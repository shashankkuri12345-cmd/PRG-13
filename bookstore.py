import sys

def calculate_discount(quantity, price):
    total = quantity * price

    if quantity <= 5:
        discount = 0
    elif quantity <= 10:
        discount = total * 5 / 100
    else:
        discount = total * 10 / 100

    final_amount = total - discount

    return total, discount, final_amount


if __name__ == "__main__":
    quantity = int(sys.argv[1])
    price = float(sys.argv[2])

    total, discount, final_amount = calculate_discount(quantity, price)

    print("Number of Books:", quantity)
    print("Price per Book:", price)
    print("Total Amount:", total)
    print("Discount:", discount)
    print("Final Payable Amount:", final_amount)