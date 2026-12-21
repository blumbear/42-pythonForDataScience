from abc import ABC, abstractmethod


class Character(ABC):
    """test"""
    @abstractmethod
    def __init__(self, first_name: str, family_name, hairs, eyes, is_alive: bool = True,):
        """test"""
        self.first_name = first_name
        self.is_alive = is_alive
        self.family_name = family_name
        self.hairs = hairs
        self.eyes = eyes

    def die(self) -> None:
        """test"""
        self.is_alive = False


class Stark(Character):
    """test"""

    def __init__(self, first_name: str, hairs: str, eyes: str, is_alive: bool = True,):
        f"""__init__Stark"""
        super().__init__(first_name, "Stark", "", hairs, eyes, is_alive)