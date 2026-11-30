prices =   [500, 1200, 800, 2500, 300] 

def apply_discount(price, discount=10):
    return price - (price * discount / 100)

print("Discount 10%:", apply_discount(1000))
print("Discount 25%:", apply_discount(1000, 25))

def total(*args):
    return sum(args)

print("Total:", total(5, 10, 15))

def describe(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

print("\nDescription:")
describe(name="praveen", course="Python", topic="Functions")

above_1000 = list(filter(lambda price: price > 1000, prices))
print("\nAbove 1000:", above_1000)

with_gst = list(map(lambda price: round(price * 1.18, 2), prices))
print("With GST:", with_gst)

below_1000 = list(filter(lambda price: price < 1000, prices))
print("Below 1000:", below_1000)

sales = [500, 1200, 800, 2500, 300]
print("\nWhile Loop:")
i = 0
while i < len(sales):
    print(sales[i])
    i += 1
