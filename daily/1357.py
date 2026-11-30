class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.customer_count = 0
        self.prices_map = {prod: price for prod, price in zip(products, prices)}     

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        total = 0
        for prod, qty in zip(product, amount) :
            total += self.prices_map[prod] * qty
        if self.customer_count % self.n == 0 :
            total *= (100 - self.discount) / 100.0
        return float(total)

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)