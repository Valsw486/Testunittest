import unittest
from main import check
from main import add, subtract, multiply, divide

from main import divide
from main import modulo  # Импортируем новую функцию



class TestMath(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 5), 7)
        self.assertNotEqual(add(3, 7), 9)

    def test_subtract(self):
        self.assertEqual(subtract(7, 4), 3)
        self.assertNotEqual(subtract(4, 2), 1)

    def test_multiply(self):
        self.assertNotEqual(multiply(2, 5), 12)
        self.assertEqual(multiply(3, 6), 18)

    def test_divide(self):
        self.assertNotEqual(divide(4, 2), 3)
        self.assertEqual(divide(20, 5), 4)

        self.assertTrue(check(2))
        self.assertTrue(check(6))
        self.assertTrue(check(220))

class TestDivide(unittest.TestCase):

    def test_divide_success(self):
        self.assertEqual(divide(10, 2), 5)

        self.assertEqual(divide(6, 3), 2)
        self.assertEqual(divide(70, 2), 35)


class TestModulo(unittest.TestCase):
    def test_modulo_success(self):
        """Тестируем корректные вычисления остатка"""
        self.assertEqual(modulo(10, 3), 1)
        self.assertEqual(modulo(15, 4), 3)
        self.assertEqual(modulo(20, 5), 0)
        self.assertEqual(modulo(7, 2), 1)
        self.assertEqual(modulo(100, 25), 0)

    def test_modulo_negative_numbers(self):
        """Тестируем работу с отрицательными числами"""
        self.assertEqual(modulo(-10, 3), 2)  # В Python: -10 % 3 = 2
        self.assertEqual(modulo(10, -3), -2)  # В Python: 10 % -3 = -2
        self.assertEqual(modulo(-10, -3), -1)  # В Python: -10 % -3 = -1

    def test_modulo_division_by_zero(self):
        """Тестируем обработку деления на ноль с использованием assertRaises"""
        # Проверяем, что при делении на ноль возникает ValueError
        with self.assertRaises(ValueError) as context:
            modulo(10, 0)

        # Проверяем текст сообщения об ошибке
        self.assertEqual(str(context.exception), 'На ноль делить нельзя')

        # Альтернативный способ использования assertRaises
        self.assertRaises(ValueError, modulo, 15, 0)
        self.assertRaises(ValueError, modulo, 0, 0)

if __name__ == '__main__':
		unittest.main()

