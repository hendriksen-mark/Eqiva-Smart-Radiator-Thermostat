from typing import Optional
from .Temperature import Temperature
from .EqivaException import EqivaException

class OpenWindowConfig():

    def __init__(self, temperature: Optional[Temperature] = None, minutes: int = 0):

        if minutes < 0 or minutes > 995 or minutes % 5 != 0:
            raise EqivaException(
                message='minutes must be between 5 and 995 in steps of 5')

        self.minutes: int = minutes
        self.temperature: Optional[Temperature] = temperature

    @staticmethod
    def fromBytes(_bytes: bytearray) -> 'OpenWindowConfig':

        w = OpenWindowConfig()
        w.temperature = Temperature.fromByte(_bytes[0])
        w.minutes = _bytes[1] * 5
        return w

    def toBytes(self) -> bytearray:

        if self.temperature is None:
            raise EqivaException(message='temperature must be set')

        return bytearray([self.temperature.toByte(), self.minutes // 5])

    def to_dict(self) -> dict:

        return {
            "temperature": self.temperature.to_dict() if self.temperature is not None else None,
            "minutes": self.minutes
        }

    def __str__(self):

        return f"OpenWindowConfig(minutes={self.minutes}, temperature={str(self.temperature)})"
