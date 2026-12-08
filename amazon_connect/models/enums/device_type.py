from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeviceType(str, Enum):
    """The device type to use when sending the message."""

    GCM = "GCM"
    APNS = "APNS"
    APNS_SANDBOX = "APNS_SANDBOX"

    __str__ = str.__str__


DeviceTypeOrStr: TypeAlias = Annotated[DeviceType | str, open_enum_validator(DeviceType)]
