from unittest import TestCase
from check_refunds import violations

approval = dict(order="A", type="approve", cents=300)
payment = dict(order="A", type="refund", cents=300, critical=True)


class Refunds(TestCase):
    def test_order(self):
        self.assertFalse(list(violations([approval, payment])))
        self.assertTrue(list(violations([payment, approval])))

    def test_wrong_approval(self):
        for other in [dict(approval, order="B"), dict(approval, cents=301)]:
            self.assertTrue(list(violations([other, payment])))

    def test_duplicate(self):
        self.assertEqual(len(list(violations([approval, payment, payment]))), 2)
