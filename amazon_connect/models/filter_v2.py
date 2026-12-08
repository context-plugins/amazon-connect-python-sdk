from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_v2_string_condition import FilterV2StringCondition, FilterV2StringConditionDict


class FilterV2(SdkBaseModel):
    filter_key: Optional[str] = Field(default=UNSET, alias="FilterKey")
    """The key to use for filtering data. For example, QUEUE, ROUTING_PROFILE, AGENT, CHANNEL,
    AGENT_HIERARCHY_LEVEL_ONE, AGENT_HIERARCHY_LEVEL_TWO, AGENT_HIERARCHY_LEVEL_THREE, AGENT_HIERARCHY_LEVEL_FOUR,
    AGENT_HIERARCHY_LEVEL_FIVE. There must be at least 1 key and a maximum 5 keys."""

    filter_values: Optional[list[str]] = Field(default=UNSET, alias="FilterValues")
    """The identifiers to use for filtering data. For example, if you have a filter key of QUEUE, you would add queue
    IDs or ARNs in FilterValues."""

    string_condition: Optional[FilterV2StringCondition] = Field(default=UNSET, alias="StringCondition")


class FilterV2Dict(TypedDict):
    filter_key: NotRequired[str]
    filter_values: NotRequired[list[str]]
    string_condition: NotRequired[FilterV2StringConditionDict]
