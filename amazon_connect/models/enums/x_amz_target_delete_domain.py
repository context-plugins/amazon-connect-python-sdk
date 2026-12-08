from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDomain(str, Enum):
    VOICE_ID_DELETE_DOMAIN = "VoiceID.DeleteDomain"

    __str__ = str.__str__


XAmzTargetDeleteDomainOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDomain | str, open_enum_validator(XAmzTargetDeleteDomain)
]
