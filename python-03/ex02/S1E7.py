from S1E9 import Character


class Baratheon(Character):
    """Representing the Baratheon family."""

    def __init__(
        self,
        name: str,
        hairs: str = "dark",
        eyes: str = "brown",
        is_alive: bool = True,
        **kwargs
    ):
        family_name = kwargs.pop("family_name", "Baratheon")

        super().__init__(
            first_name=name,
            family_name=family_name,
            hairs=hairs,
            eyes=eyes,
            is_alive=is_alive,
            **kwargs
        )

    def __str__(self):
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"

    def __repr__(self):
        return self.__str__()


class Lannister(Character):
    """Representing the Lannister family."""

    def __init__(
        self,
        first_name: str,
        hairs: str = "light",
        eyes: str = "blue",
        is_alive: bool = True,
        family_name: str = "Lannister",
        **kwargs
    ):
        super().__init__(
            first_name=first_name,
            family_name=family_name,
            hairs=hairs,
            eyes=eyes,
            is_alive=is_alive,
            **kwargs
        )

    @classmethod
    def create_lannister(
        cls,
        first_name: str,
        is_alive: bool = True
    ):
        return cls(first_name, is_alive=is_alive)

    def __str__(self):
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"

    def __repr__(self):
        return self.__str__()