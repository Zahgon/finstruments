import uuid
from datetime import date
from itertools import chain
from typing import List

from pydantic import Field

from finstruments.common.base import Base
from finstruments.common.decorators import serializable
from finstruments.instrument import BaseInstrument


@serializable
class Position(Base):
    """
    A position is composed of instrument and size.
    """

    instrument: BaseInstrument
    size: float
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))


@serializable
class Trade(Base):
    """
    A trade, which could involve a number of instruments. For example, as straddle could be managed as a single unit,
    but it is composed of a call and a put.
    """

    positions: List[Position] = Field(default_factory=lambda: [])

    def get_expired_positions(self, as_of_date: date) -> List[Position]:
        pass

    def filter_expired_positions(self, as_of_date: date) -> "Trade":
        pass

    def filter_positions(self, ids: List[str]) -> "Trade":
        pass


@serializable
class Portfolio(Base):
    """
    A list of trades. For example, multiple straddles.
    """

    trades: List[Trade] = Field(default_factory=lambda: [])

    def __sub__(self, other) -> List[Position]:
        return list(set(self.positions) - set(other.positions))

    def get_expired_positions(self, as_of_date: date) -> List[Position]:
        pass

    def filter_expired_positions(self, as_of_date: date) -> "Portfolio":
        pass

    def filter_positions(self, ids: List[str]) -> "Portfolio":
        pass

    @property
    def positions(self) -> List[Position]:
        pass

    def add_trade(self, trade: Trade) -> "Portfolio":
        pass

    def add_position(self, position: Position) -> "Portfolio":
        pass
