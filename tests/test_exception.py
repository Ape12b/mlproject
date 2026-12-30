import sys
import unittest
from src.exception import CustomException


def fail():
    return 10 / 0


class ExceptionTests(unittest.TestCase):
    def test_wrapping_active_exception(self):
        try:
            fail()
        except ZeroDivisionError as err:
            wrapped = CustomException(err, sys)
            self.assertIn("ZeroDivisionError", str(wrapped))
            self.assertIn("division by zero", str(wrapped))

    def test_message_without_exception(self):
        self.assertIn("no active exception", str(CustomException("missing data")))
