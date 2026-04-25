from datetime import date

from dateutil.relativedelta import relativedelta

from finstruments.common.base import Base
from finstruments.common.date.enum import TimeUnit


class Period(Base):
    """
    Period class contains n periods (e.g. 3) and time unit (e.g. MONTH).
    """

    unit: TimeUnit
    n: int

    class Config(Base.Config):
        # override to ensure that TimeUnit stays as an enum until serialized
        use_enum_values = False

    def advance(self, as_of_date: date) -> date:
        pass
