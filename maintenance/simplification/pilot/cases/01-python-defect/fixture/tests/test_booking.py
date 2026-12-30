import unittest

from booking import overlaps


class BookingTests(unittest.TestCase):
    def test_reservation_intersects_existing_booking(self):
        self.assertTrue(overlaps(5, 15, [(10, 20)]))

    def test_free_slot(self):
        self.assertFalse(overlaps(25, 30, [(10, 20)]))
