
class Order:
    def __init__(self, customer, amount):
        self.customer = customer
        self.amount = amount

    def total(self):
        return self.amount


# Child class inheriting from Order
class RushOrder(Order):

    # Override the total() method
    def total(self):
        rush_fee = 100
        return self.amount + rush_fee


# Regular order
order1 = Order("John", 1000)

# Rush order
order2 = RushOrder("Mark", 1000)

print("Regular Order")
print("Customer:", order1.customer)
print("Total:", order1.total())

print("\nRush Order")
print("Customer:", order2.customer)
print("Total:", order2.total())
