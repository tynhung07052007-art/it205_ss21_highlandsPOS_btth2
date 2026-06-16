import unittest
from pos_logic import add_to_order, calculate_total, current_order

class TestHighlandsPOS(unittest.TestCase):
    def setUp(self):
        current_order.clear()
        
    def test_calculate_total(self):
        add_to_order("P1", 2)
        add_to_order("F1", 1)
        result_total = calculate_total(current_order)
        self.assertEqual(result_total, 125000)
        
    def test_invalid_quantity(self):
        with self.assertRaises(Exception) as context:
            add_to_order("T1", -1)
        self.assertIn("InvalidQuantityError", str(context.exception))
        
    def test_item_not_found(self):
        with self.assertRaises(Exception) as context:
            add_to_order("X9", 1)
        self.assertIn("ItemNotFoundError", str(context.exception))
        
    def test_invalid_quantity_type(self):
        with self.assertRaises(Exception) as context:
            add_to_order("P1", "hai")
        self.assertIn("ValueError", str(context.exception))
        
if __name__ == "__main__":
    unittest.main()