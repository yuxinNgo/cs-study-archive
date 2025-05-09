import unittest
from src.search import binary_search
from src.fibonacci import fib
from src.hashing import sha256_text
from src.merge_sort import merge_sort
from src.slug import to_slug


class TestCoreUtils(unittest.TestCase):
    def test_binary_search(self):
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 7), 3)
        self.assertEqual(binary_search([1, 3, 5], 2), -1)

    def test_fib(self):
        self.assertEqual(fib(0), 0)
        self.assertEqual(fib(10), 55)

    def test_merge_sort(self):
        self.assertEqual(merge_sort([5, 2, 9, 1, 5, 6]), [1, 2, 5, 5, 6, 9])

    def test_slug_and_hash(self):
        self.assertEqual(to_slug("Hello, World 2026!"), "hello-world-2026")
        self.assertEqual(len(sha256_text("abc")), 64)


if __name__ == "__main__":
    unittest.main()
