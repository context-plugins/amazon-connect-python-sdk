from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .common_attribute_and_condition import CommonAttributeAndCondition, CommonAttributeAndConditionDict
from .tag_condition import TagCondition, TagConditionDict


class ControlPlaneAttributeFilter(SdkBaseModel):
    or_conditions: Optional[list[CommonAttributeAndCondition]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions which would be applied together with an OR condition."""

    and_condition: Optional[CommonAttributeAndCondition] = Field(default=UNSET, alias="AndCondition")
    tag_condition: Optional[TagCondition] = Field(default=UNSET, alias="TagCondition")


class ControlPlaneAttributeFilterDict(TypedDict):
    or_conditions: NotRequired[list[CommonAttributeAndConditionDict]]
    and_condition: NotRequired[CommonAttributeAndConditionDict]
    tag_condition: NotRequired[TagConditionDict]
