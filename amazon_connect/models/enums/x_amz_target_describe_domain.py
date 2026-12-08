from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDomain(str, Enum):
    VOICE_ID_DESCRIBE_DOMAIN = "VoiceID.DescribeDomain"

    __str__ = str.__str__


XAmzTargetDescribeDomainOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDomain | str, open_enum_validator(XAmzTargetDescribeDomain)
]
