from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PhoneTypePhoneNumberConfig(str, Enum):
    """The phone type. Valid values: SOFT_PHONE, DESK_PHONE."""

    SOFT_PHONE = "SOFT_PHONE"
    DESK_PHONE = "DESK_PHONE"

    __str__ = str.__str__


PhoneTypePhoneNumberConfigOrStr: TypeAlias = Annotated[
    PhoneTypePhoneNumberConfig | str, open_enum_validator(PhoneTypePhoneNumberConfig)
]
