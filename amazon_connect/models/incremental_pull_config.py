from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IncrementalPullConfig(SdkBaseModel):
    datetime_type_field_name: Optional[str] = Field(default=UNSET, alias="DatetimeTypeFieldName")
    """A field that specifies the date time or timestamp field as the criteria to use when importing incremental records
    from the source."""


class IncrementalPullConfigDict(TypedDict):
    datetime_type_field_name: NotRequired[str]
