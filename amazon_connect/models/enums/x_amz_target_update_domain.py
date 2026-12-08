from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDomain(str, Enum):
    VOICE_ID_UPDATE_DOMAIN = "VoiceID.UpdateDomain"

    __str__ = str.__str__


XAmzTargetUpdateDomainOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDomain | str, open_enum_validator(XAmzTargetUpdateDomain)
]
