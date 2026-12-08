from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule_attribute_filter import RuleAttributeFilter, RuleAttributeFilterDict


class RulesSearchFilter(SdkBaseModel):
    attribute_filter: Optional[RuleAttributeFilter] = Field(default=UNSET, alias="AttributeFilter")


class RulesSearchFilterDict(TypedDict):
    attribute_filter: NotRequired[RuleAttributeFilterDict]
