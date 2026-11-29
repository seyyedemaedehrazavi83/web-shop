class Product:
    def __init__(self, sku, name, price):
        if not sku:
            raise ValueError("sku iss required")
        self.sku = sku
        self.name = name
        self.price = price

def find_by_name(products, text):
    return [p for p in products if text.lower() in p.name.lower()]


def apply_discount(price , percen):
    percen = max(min(percen , 100),0)
    return price * (100 - percen) / 100



def add_tax(price , rate=0.15):
    return price * (1 + rate)

def apply_coupon(price):
    return max(price - 5, 0)


def format_price(price):
 return f"{price:,} Toman"


def list_name(products):
 return [p.name for p in products]

def in_stock(stock , sku):
      return stock.get(sku , 0) > 0

def count_products(products):
    return len(products)

def search_by_name(products, search_term):
    return [p for p in products if search_term.lower() in p.name.lower()]


def low_stock(stock, limit=5):
 return [sku for sku, qty in stock.items() if qty < limit]

