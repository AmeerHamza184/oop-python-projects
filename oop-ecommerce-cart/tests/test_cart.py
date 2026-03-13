import unittest

from src.cart import Product, ShoppingCart, NoDiscount, PercentageDiscount


class TestCart(unittest.TestCase):

    def setUp(self):

        self.product1 = Product("SKU1", "Laptop", 1000)
        self.product2 = Product("SKU2", "Mouse", 50)

    def test_add_product(self):

        cart = ShoppingCart(NoDiscount())

        cart.add(self.product1, 1)

        self.assertEqual(cart.subtotal(), 1000)

    def test_add_multiple_quantity(self):

        cart = ShoppingCart(NoDiscount())

        cart.add(self.product2, 3)

        self.assertEqual(cart.subtotal(), 150)

    def test_remove_product(self):

        cart = ShoppingCart(NoDiscount())

        cart.add(self.product1, 1)
        cart.remove("SKU1")

        self.assertEqual(cart.subtotal(), 0)

    def test_update_quantity(self):

        cart = ShoppingCart(NoDiscount())

        cart.add(self.product2, 1)
        cart.update("SKU2", 4)

        self.assertEqual(cart.subtotal(), 200)

    def test_percentage_discount(self):

        cart = ShoppingCart(PercentageDiscount(10))

        cart.add(self.product1, 1)

        self.assertEqual(cart.total(), 900)

    def test_invalid_price(self):

        with self.assertRaises(ValueError):
            Product("SKU3", "Invalid", -10)

    def test_invalid_quantity(self):

        cart = ShoppingCart(NoDiscount())

        with self.assertRaises(ValueError):
            cart.add(self.product1, 0)

    def test_remove_missing_product(self):

        cart = ShoppingCart(NoDiscount())

        with self.assertRaises(KeyError):
            cart.remove("SKU404")


if __name__ == "__main__":
    unittest.main()