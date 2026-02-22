import enum


class Action(enum.Enum):
    BUY = "BUY"
    SELL = "SELL"

    def __str__(self) -> str:
        return self.value

    def __eq__(self, other):
        return self.value == other.value

    @classmethod
    def available_actions(cls) -> list[str]:
        # BUY, SELL
        return [action.value for action in cls]
