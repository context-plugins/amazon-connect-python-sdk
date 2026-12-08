from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_search_contacts_timestamp_condition import TypeSearchContactsTimestampConditionOrStr


class SearchContactsTimestampCondition(SdkBaseModel):
    type_: TypeSearchContactsTimestampConditionOrStr = Field(alias="Type")
    """Type of the timestamps to use for the filter."""

    condition_type: Literal["NOT_EXISTS"] = Field(default="NOT_EXISTS", alias="ConditionType")
    """Condition of the timestamp on the contact."""


class SearchContactsTimestampConditionDict(TypedDict):
    type_: TypeSearchContactsTimestampConditionOrStr
    condition_type: Literal["NOT_EXISTS"]
