from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .detected_profile_object_type import DetectedProfileObjectType, DetectedProfileObjectTypeDict


class DetectProfileObjectTypeResponse(SdkBaseModel):
    detected_profile_object_types: Optional[list[DetectedProfileObjectType]] = Field(
        default=UNSET, alias="DetectedProfileObjectTypes"
    )
    """Detected ProfileObjectType mappings from given objects. A maximum of one mapping is supported."""


class DetectProfileObjectTypeResponseDict(TypedDict):
    detected_profile_object_types: NotRequired[list[DetectedProfileObjectTypeDict]]
