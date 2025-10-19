class Item:
    def __init__(self, name, qty, price):
        self.name, self.qty, self.price = name, qty, price
    def value(self): return self.qty * self.price

class Inventory:
    def __init__(self): self.items = []
    def add(self, item): self.items.append(item)
    def total_value(self): return sum(i.value() for i in self.items)
    def report(self):
        for i in self.items:
            print(f"{i.name:<10}{i.qty:<5}{i.price:<8}{i.value():<10}")
        print(f"Total: {self.total_value()}")

inv = Inventory()
inv.add(Item("Mouse", 10, 250))
inv.add(Item("Keyboard", 5, 700))
inv.report()
