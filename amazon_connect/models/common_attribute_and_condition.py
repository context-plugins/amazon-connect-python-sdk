from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_condition import TagCondition, TagConditionDict


class CommonAttributeAndCondition(SdkBaseModel):
    tag_conditions: Optional[list[TagCondition]] = Field(default=UNSET, alias="TagConditions")
    """A leaf node condition which can be used to specify a tag condition."""


class CommonAttributeAndConditionDict(TypedDict):
    tag_conditions: NotRequired[list[TagConditionDict]]
