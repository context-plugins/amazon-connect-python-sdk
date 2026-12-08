from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StandardIdentifier(str, Enum):
    PROFILE = "PROFILE"
    ASSET = "ASSET"
    CASE = "CASE"
    DEVICE = "DEVICE"
    WEB_ANALYTICS = "WEB_ANALYTICS"
    ORDER = "ORDER"
    COMMUNICATION_RECORD = "COMMUNICATION_RECORD"
    AIR_PREFERENCE = "AIR_PREFERENCE"
    HOTEL_PREFERENCE = "HOTEL_PREFERENCE"
    AIR_BOOKING = "AIR_BOOKING"
    AIR_SEGMENT = "AIR_SEGMENT"
    HOTEL_RESERVATION = "HOTEL_RESERVATION"
    HOTEL_STAY_REVENUE = "HOTEL_STAY_REVENUE"
    LOYALTY = "LOYALTY"
    LOYALTY_TRANSACTION = "LOYALTY_TRANSACTION"
    LOYALTY_PROMOTION = "LOYALTY_PROMOTION"
    UNIQUE = "UNIQUE"
    SECONDARY = "SECONDARY"
    LOOKUP_ONLY = "LOOKUP_ONLY"
    NEW_ONLY = "NEW_ONLY"

    __str__ = str.__str__


StandardIdentifierOrStr: TypeAlias = Annotated[StandardIdentifier | str, open_enum_validator(StandardIdentifier)]
