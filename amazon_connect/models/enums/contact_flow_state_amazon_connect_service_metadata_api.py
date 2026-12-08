from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContactFlowStateAmazonConnectServiceMetadataApi(str, Enum):
    """The state of flow."""

    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"

    __str__ = str.__str__


ContactFlowStateAmazonConnectServiceMetadataApiOrStr: TypeAlias = Annotated[
    ContactFlowStateAmazonConnectServiceMetadataApi | str,
    open_enum_validator(ContactFlowStateAmazonConnectServiceMetadataApi),
]
