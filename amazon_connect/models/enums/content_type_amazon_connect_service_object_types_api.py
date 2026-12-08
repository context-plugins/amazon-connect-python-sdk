from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContentTypeAmazonConnectServiceObjectTypesApi(str, Enum):
    """The content type of the field. Used for determining equality when searching."""

    STRING = "STRING"
    NUMBER = "NUMBER"
    PHONE_NUMBER = "PHONE_NUMBER"
    EMAIL_ADDRESS = "EMAIL_ADDRESS"
    NAME = "NAME"

    __str__ = str.__str__


ContentTypeAmazonConnectServiceObjectTypesApiOrStr: TypeAlias = Annotated[
    ContentTypeAmazonConnectServiceObjectTypesApi | str,
    open_enum_validator(ContentTypeAmazonConnectServiceObjectTypesApi),
]
