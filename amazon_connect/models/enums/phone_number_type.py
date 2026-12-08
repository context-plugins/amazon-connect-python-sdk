from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PhoneNumberType(str, Enum):
    """The type of phone number."""

    TOLL_FREE = "TOLL_FREE"
    DID = "DID"
    UIFN = "UIFN"
    SHARED = "SHARED"
    THIRD_PARTY_TF = "THIRD_PARTY_TF"
    THIRD_PARTY_DID = "THIRD_PARTY_DID"
    SHORT_CODE = "SHORT_CODE"

    __str__ = str.__str__


PhoneNumberTypeOrStr: TypeAlias = Annotated[PhoneNumberType | str, open_enum_validator(PhoneNumberType)]
