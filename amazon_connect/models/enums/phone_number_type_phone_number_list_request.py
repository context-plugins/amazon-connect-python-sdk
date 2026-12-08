from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PhoneNumberTypePhoneNumberListRequest(str, Enum):
    TOLL_FREE = "TOLL_FREE"
    DID = "DID"
    UIFN = "UIFN"
    SHARED = "SHARED"
    THIRD_PARTY_TF = "THIRD_PARTY_TF"
    THIRD_PARTY_DID = "THIRD_PARTY_DID"
    SHORT_CODE = "SHORT_CODE"

    __str__ = str.__str__


PhoneNumberTypePhoneNumberListRequestOrStr: TypeAlias = Annotated[
    PhoneNumberTypePhoneNumberListRequest | str, open_enum_validator(PhoneNumberTypePhoneNumberListRequest)
]
