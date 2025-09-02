try:
    amount = int(input("Enter the amount you want to withdraw: "))
    valid_bills = [500, 1000, 2000, 5000]


    def is_valid(amount):
        for bill in reversed(valid_bills):
            count = amount // bill
            amount -= count * bill
        return amount == 0


    if is_valid(amount):
        print("The amount can be withdrawn.")
    else:
        print("It is impossible to withdraw such an amount. Please contact another ATM.")
except ValueError:
    print("Error:enter an integer.")