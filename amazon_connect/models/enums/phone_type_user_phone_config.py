from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PhoneTypeUserPhoneConfig(str, Enum):
    """The phone type."""

    SOFT_PHONE = "SOFT_PHONE"
    DESK_PHONE = "DESK_PHONE"

    __str__ = str.__str__


PhoneTypeUserPhoneConfigOrStr: TypeAlias = Annotated[
    PhoneTypeUserPhoneConfig | str, open_enum_validator(PhoneTypeUserPhoneConfig)
]
