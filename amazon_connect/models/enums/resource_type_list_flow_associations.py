from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeListFlowAssociations(str, Enum):
    WHATSAPP_MESSAGING_PHONE_NUMBER = "WHATSAPP_MESSAGING_PHONE_NUMBER"
    VOICE_PHONE_NUMBER = "VOICE_PHONE_NUMBER"
    INBOUND_EMAIL = "INBOUND_EMAIL"
    OUTBOUND_EMAIL = "OUTBOUND_EMAIL"
    ANALYTICS_CONNECTOR = "ANALYTICS_CONNECTOR"

    __str__ = str.__str__


ResourceTypeListFlowAssociationsOrStr: TypeAlias = Annotated[
    ResourceTypeListFlowAssociations | str, open_enum_validator(ResourceTypeListFlowAssociations)
]
