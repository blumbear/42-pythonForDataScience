from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Representing Joffrey Baratheon."""

    def __init__(self, first_name: str):
        super().__init__(first_name)

    @property
    def eyes(self):
        return self._eyes

    @eyes.setter
    def eyes(self, value):
        self._eyes = value

    @property
    def hairs(self):
        return self._hairs

    @hairs.setter
    def hairs(self, value):
        self._hairs = value

    def get_eyes(self):
        return self.eyes

    def get_hairs(self):
        return self.hairs

    def set_eyes(self, value):
        self.eyes = value

    def set_hairs(self, value):
        self.hairs = value