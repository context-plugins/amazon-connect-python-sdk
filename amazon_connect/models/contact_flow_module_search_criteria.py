from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_condition import StateConditionOrStr
from .enums.status_condition import StatusConditionOrStr
from .string_condition import StringCondition, StringConditionDict


class ContactFlowModuleSearchCriteria(SdkBaseModel):
    or_conditions: Optional[list[ContactFlowModuleSearchCriteria]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions which would be applied together with an OR condition."""

    and_conditions: Optional[list[ContactFlowModuleSearchCriteria]] = Field(default=UNSET, alias="AndConditions")
    """A list of conditions which would be applied together with an AND condition."""

    string_condition: Optional[StringCondition] = Field(default=UNSET, alias="StringCondition")
    state_condition: Optional[StateConditionOrStr] = Field(default=UNSET, alias="StateCondition")
    """The state of the flow."""

    status_condition: Optional[StatusConditionOrStr] = Field(default=UNSET, alias="StatusCondition")
    """The status of the flow."""


class ContactFlowModuleSearchCriteriaDict(TypedDict):
    or_conditions: NotRequired[list[ContactFlowModuleSearchCriteriaDict]]
    and_conditions: NotRequired[list[ContactFlowModuleSearchCriteriaDict]]
    string_condition: NotRequired[StringConditionDict]
    state_condition: NotRequired[StateConditionOrStr]
    status_condition: NotRequired[StatusConditionOrStr]
