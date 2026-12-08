from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeVariantJuscbe(str, Enum):
    SMS_PHONE_NUMBER = "SMS_PHONE_NUMBER"
    INBOUND_EMAIL = "INBOUND_EMAIL"
    OUTBOUND_EMAIL = "OUTBOUND_EMAIL"
    ANALYTICS_CONNECTOR = "ANALYTICS_CONNECTOR"
    WHATSAPP_MESSAGING_PHONE_NUMBER = "WHATSAPP_MESSAGING_PHONE_NUMBER"

    __str__ = str.__str__


ResourceTypeVariantJuscbeOrStr: TypeAlias = Annotated[
    ResourceTypeVariantJuscbe | str, open_enum_validator(ResourceTypeVariantJuscbe)
]
