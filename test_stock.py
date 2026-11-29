# test_stock.py
from shop import search_by_name

class DummyProduct:
    def init(self, name, sku):
        self.name = name
        self.sku = sku

def test_find_case_insensitive():
    products = [DummyProduct("Keyboard", "B2")]
    assert [p.sku for p in search_by_name(products, "KEY")] == ["B2"]

from shop import low_stock
assert low_stock({"P001": 3, "P002": 9}) == ["P001"]
