import unittest

from rooms.store import Conflict, Store


class StoreTest(unittest.TestCase):
    def setUp(self):
        self.store = Store(":memory:")

    def test_book_and_list(self):
        self.store.book("Blue", "2026-12-18T10:00", "2026-12-18T11:00", "ana")
        self.assertEqual(len(self.store.list("Blue")), 1)
        self.assertEqual(self.store.list("Red"), [])

    def test_overlap_is_refused(self):
        self.store.book("Blue", "2026-12-18T10:00", "2026-12-18T11:00", "ana")
        with self.assertRaises(Conflict):
            self.store.book("Blue", "2026-12-18T10:30", "2026-12-18T11:30", "luis")

    def test_back_to_back_is_fine(self):
        self.store.book("Blue", "2026-12-18T10:00", "2026-12-18T11:00", "ana")
        self.store.book("Blue", "2026-12-18T11:00", "2026-12-18T12:00", "luis")
        self.assertEqual(len(self.store.list()), 2)

    def test_cancel(self):
        new_id = self.store.book("Blue", "2026-12-18T10:00", "2026-12-18T11:00", "ana")
        self.store.cancel(new_id)
        self.assertEqual(self.store.list(), [])

    def test_start_after_end(self):
        with self.assertRaises(ValueError):
            self.store.book("Blue", "2026-12-18T11:00", "2026-12-18T10:00", "ana")


if __name__ == "__main__":
    unittest.main()
