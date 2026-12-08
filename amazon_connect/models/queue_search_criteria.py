from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.queue_type_condition import QueueTypeConditionOrStr
from .string_condition import StringCondition, StringConditionDict


class QueueSearchCriteria(SdkBaseModel):
    or_conditions: Optional[list[QueueSearchCriteria]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions which would be applied together with an OR condition."""

    and_conditions: Optional[list[QueueSearchCriteria]] = Field(default=UNSET, alias="AndConditions")
    """A list of conditions which would be applied together with an AND condition."""

    string_condition: Optional[StringCondition] = Field(default=UNSET, alias="StringCondition")
    queue_type_condition: Optional[QueueTypeConditionOrStr] = Field(default=UNSET, alias="QueueTypeCondition")
    """The type of queue."""


class QueueSearchCriteriaDict(TypedDict):
    or_conditions: NotRequired[list[QueueSearchCriteriaDict]]
    and_conditions: NotRequired[list[QueueSearchCriteriaDict]]
    string_condition: NotRequired[StringConditionDict]
    queue_type_condition: NotRequired[QueueTypeConditionOrStr]
