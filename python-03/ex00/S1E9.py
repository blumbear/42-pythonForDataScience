from abc import ABC, abstractmethod


class Character(ABC):
    """test"""
    @abstractmethod
    def __init__(self, name: str, is_alive: bool = True):
        """test"""
        self.name = name
        self.is_alive = is_alive

    def die(self) -> None:
        """test"""
        self.is_alive = False


class Stark(Character):
    """test"""

    def __init__(self, name: str, is_alive: bool = True):
        """test"""
        super().__init__(name, is_alive)