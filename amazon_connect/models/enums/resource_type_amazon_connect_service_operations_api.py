from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeAmazonConnectServiceOperationsApi(str, Enum):
    """The type of resource association."""

    WHATSAPP_MESSAGING_PHONE_NUMBER = "WHATSAPP_MESSAGING_PHONE_NUMBER"
    VOICE_PHONE_NUMBER = "VOICE_PHONE_NUMBER"
    INBOUND_EMAIL = "INBOUND_EMAIL"
    OUTBOUND_EMAIL = "OUTBOUND_EMAIL"
    ANALYTICS_CONNECTOR = "ANALYTICS_CONNECTOR"

    __str__ = str.__str__


ResourceTypeAmazonConnectServiceOperationsApiOrStr: TypeAlias = Annotated[
    ResourceTypeAmazonConnectServiceOperationsApi | str,
    open_enum_validator(ResourceTypeAmazonConnectServiceOperationsApi),
]
