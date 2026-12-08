from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .string_condition import StringCondition, StringConditionDict


class AgentStatusSearchCriteria(SdkBaseModel):
    or_conditions: Optional[list[AgentStatusSearchCriteria]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions which would be applied together with an OR condition."""

    and_conditions: Optional[list[AgentStatusSearchCriteria]] = Field(default=UNSET, alias="AndConditions")
    """A leaf node condition which can be used to specify a string condition. The currently supported values for
    FieldName are name, description, state, type, displayOrder, and resourceID."""

    string_condition: Optional[StringCondition] = Field(default=UNSET, alias="StringCondition")


class AgentStatusSearchCriteriaDict(TypedDict):
    or_conditions: NotRequired[list[AgentStatusSearchCriteriaDict]]
    and_conditions: NotRequired[list[AgentStatusSearchCriteriaDict]]
    string_condition: NotRequired[StringConditionDict]
