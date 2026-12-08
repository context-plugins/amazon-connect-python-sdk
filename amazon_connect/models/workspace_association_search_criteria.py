from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .string_condition import StringCondition, StringConditionDict


class WorkspaceAssociationSearchCriteria(SdkBaseModel):
    or_conditions: Optional[list[WorkspaceAssociationSearchCriteria]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions to be met, where at least one condition must be satisfied."""

    and_conditions: Optional[list[WorkspaceAssociationSearchCriteria]] = Field(default=UNSET, alias="AndConditions")
    """A list of conditions that must all be satisfied."""

    string_condition: Optional[StringCondition] = Field(default=UNSET, alias="StringCondition")


class WorkspaceAssociationSearchCriteriaDict(TypedDict):
    or_conditions: NotRequired[list[WorkspaceAssociationSearchCriteriaDict]]
    and_conditions: NotRequired[list[WorkspaceAssociationSearchCriteriaDict]]
    string_condition: NotRequired[StringConditionDict]
