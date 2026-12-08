from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonConnectServiceTagsApi(str, Enum):
    VOICE_ID_LIST_TAGS_FOR_RESOURCE = "VoiceID.ListTagsForResource"

    __str__ = str.__str__


XAmzTargetAmazonConnectServiceTagsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonConnectServiceTagsApi | str, open_enum_validator(XAmzTargetAmazonConnectServiceTagsApi)
]
