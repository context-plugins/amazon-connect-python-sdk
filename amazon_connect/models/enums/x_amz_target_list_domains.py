from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDomains(str, Enum):
    VOICE_ID_LIST_DOMAINS = "VoiceID.ListDomains"

    __str__ = str.__str__


XAmzTargetListDomainsOrStr: TypeAlias = Annotated[
    XAmzTargetListDomains | str, open_enum_validator(XAmzTargetListDomains)
]
