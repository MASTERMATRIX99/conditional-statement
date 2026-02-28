actual_cost = float(input("enter the actual cost of the item: "))
selling_price = float(input("enter the selling price of the item: "))
if (selling_price > actual_cost):
    amount = selling_price - actual_cost
    print("Total profit is = {}".format(amount))
else:
    print("No profit.")