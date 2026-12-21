from datetime import datetime, timedelta
from typing import Optional

class Vacation():

    def __init__(self, until: Optional[datetime] = None):

        self.until: Optional[datetime] = (
            until - timedelta(minutes=until.minute % 30)) if until else None

    @staticmethod
    def fromBytes(_bytes: bytearray) -> 'Vacation':

        v = Vacation()
        if _bytes[0] > 0:
            v.until = datetime(day=_bytes[0], month=_bytes[3], year=2000 +
                               _bytes[1], hour=_bytes[2] // 2, minute=_bytes[2] % 2 * 30)
        return v

    def toBytes(self) -> bytearray:

        if self.until is None:
            raise ValueError("Vacation 'until' is not set")

        return bytearray([self.until.day, self.until.year - 2000, self.until.hour * 2 + self.until.minute // 30, self.until.month])

    def to_dict(self) -> dict:

        return {
            "until": (self.until.strftime("%Y-%m-%d %H:%M") if self.until else None)
        }

    def __str__(self):

        return f"Vacation(until={self.until.strftime('%Y-%m-%d %H:%M') if self.until else 'off'})"
