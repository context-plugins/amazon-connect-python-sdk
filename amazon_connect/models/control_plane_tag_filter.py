from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_condition import TagCondition, TagConditionDict


class ControlPlaneTagFilter(SdkBaseModel):
    or_conditions: Optional[list[list[TagCondition]]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions which would be applied together with an OR condition."""

    and_conditions: Optional[list[TagCondition]] = Field(default=UNSET, alias="AndConditions")
    """A list of conditions which would be applied together with an AND condition."""

    tag_condition: Optional[TagCondition] = Field(default=UNSET, alias="TagCondition")


class ControlPlaneTagFilterDict(TypedDict):
    or_conditions: NotRequired[list[list[TagConditionDict]]]
    and_conditions: NotRequired[list[TagConditionDict]]
    tag_condition: NotRequired[TagConditionDict]
