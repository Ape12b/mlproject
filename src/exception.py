"""Small exception helper for the student-performance package scaffold."""
import sys
import traceback


class CustomException(Exception):
    def __init__(self, message, error_detail=sys):
        self.message = str(message)
        super().__init__(self.message)
        self.print_exception_info(self.message, error_detail)

    def print_exception_info(self, message, error_detail):
        exc_type, _, exc_tb = error_detail.exc_info()
        if exc_tb is None:
            self.error_message = f"Custom Exception: [{message}] (no active exception)"
            return
        # The final traceback frame is the actual failure location.
        frame = traceback.extract_tb(exc_tb)[-1]
        self.error_message = (
            f"Custom Exception: [{message}] in File: [{frame.filename}] at "
            f"Location: Line [{frame.lineno}]\nException Type: [{exc_type.__name__}]"
        )

    def __str__(self):
        return self.error_message
