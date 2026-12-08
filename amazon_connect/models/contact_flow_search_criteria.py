from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_condition import StateConditionOrStr
from .enums.status_condition import StatusConditionOrStr
from .enums.type_condition import TypeConditionOrStr
from .string_condition import StringCondition, StringConditionDict


class ContactFlowSearchCriteria(SdkBaseModel):
    or_conditions: Optional[list[ContactFlowSearchCriteria]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions which would be applied together with an OR condition."""

    and_conditions: Optional[list[ContactFlowSearchCriteria]] = Field(default=UNSET, alias="AndConditions")
    """A list of conditions which would be applied together with an AND condition."""

    string_condition: Optional[StringCondition] = Field(default=UNSET, alias="StringCondition")
    type_condition: Optional[TypeConditionOrStr] = Field(default=UNSET, alias="TypeCondition")
    """The type of flow."""

    state_condition: Optional[StateConditionOrStr] = Field(default=UNSET, alias="StateCondition")
    """The state of the flow."""

    status_condition: Optional[StatusConditionOrStr] = Field(default=UNSET, alias="StatusCondition")
    """The status of the flow."""


class ContactFlowSearchCriteriaDict(TypedDict):
    or_conditions: NotRequired[list[ContactFlowSearchCriteriaDict]]
    and_conditions: NotRequired[list[ContactFlowSearchCriteriaDict]]
    string_condition: NotRequired[StringConditionDict]
    type_condition: NotRequired[TypeConditionOrStr]
    state_condition: NotRequired[StateConditionOrStr]
    status_condition: NotRequired[StatusConditionOrStr]
