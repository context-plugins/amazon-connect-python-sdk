from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .object_type_field import ObjectTypeField, ObjectTypeFieldDict


class DetectedProfileObjectType(SdkBaseModel):
    source_last_updated_timestamp_format: Optional[str] = Field(default=UNSET, alias="SourceLastUpdatedTimestampFormat")
    """The format of sourceLastUpdatedTimestamp that was detected in fields."""

    fields: Optional[dict[str, ObjectTypeField]] = Field(default=UNSET, alias="Fields")
    """A map of the name and the ObjectType field."""

    keys: Optional[dict[str, Any]] = Field(default=UNSET, alias="Keys")
    """A list of unique keys that can be used to map data to a profile."""


class DetectedProfileObjectTypeDict(TypedDict):
    source_last_updated_timestamp_format: NotRequired[str]
    fields: NotRequired[dict[str, ObjectTypeFieldDict]]
    keys: NotRequired[dict[str, Any]]
