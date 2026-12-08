from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonConnectServiceContactsApi(str, Enum):
    """Type of endpoint."""

    TELEPHONE_NUMBER = "TELEPHONE_NUMBER"
    VOIP = "VOIP"
    CONTACT_FLOW = "CONTACT_FLOW"
    CONNECT_PHONENUMBER_ARN = "CONNECT_PHONENUMBER_ARN"
    EMAIL_ADDRESS = "EMAIL_ADDRESS"

    __str__ = str.__str__


TypeAmazonConnectServiceContactsApiOrStr: TypeAlias = Annotated[
    TypeAmazonConnectServiceContactsApi | str, open_enum_validator(TypeAmazonConnectServiceContactsApi)
]
