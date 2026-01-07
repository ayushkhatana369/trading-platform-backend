from enum import Enum


class StrategyType(str, Enum):
    moving_average = "moving_average"
    buy_and_hold = "buy_and_hold"
