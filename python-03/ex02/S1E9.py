from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract class representing a character."""

    @abstractmethod
    def __init__(
        self,
        first_name: str,
        family_name: str,
        hairs: str,
        eyes: str,
        is_alive: bool = True
    ):
        self.first_name = first_name
        self.is_alive = is_alive
        self.family_name = family_name
        self.eyes = eyes
        self.hairs = hairs

    def die(self) -> None:
        self.is_alive = False


class Stark(Character):
    """Representing the Stark family."""

    def __init__(
        self,
        first_name: str,
        hairs: str = "",
        eyes: str = "",
        is_alive: bool = True
    ):
        super().__init__(
            first_name,
            "Stark",
            hairs,
            eyes,
            is_alive
        )