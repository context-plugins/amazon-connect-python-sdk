from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_condition_test_case_search_criteria import StatusConditionTestCaseSearchCriteriaOrStr
from .string_condition import StringCondition, StringConditionDict


class TestCaseSearchCriteria(SdkBaseModel):
    or_conditions: Optional[list[TestCaseSearchCriteria]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions which would be applied together with an OR condition."""

    and_conditions: Optional[list[TestCaseSearchCriteria]] = Field(default=UNSET, alias="AndConditions")
    """A list of conditions which would be applied together with an AND condition."""

    string_condition: Optional[StringCondition] = Field(default=UNSET, alias="StringCondition")
    status_condition: Optional[StatusConditionTestCaseSearchCriteriaOrStr] = Field(
        default=UNSET, alias="StatusCondition"
    )
    """The status of the test case."""


class TestCaseSearchCriteriaDict(TypedDict):
    or_conditions: NotRequired[list[TestCaseSearchCriteriaDict]]
    and_conditions: NotRequired[list[TestCaseSearchCriteriaDict]]
    string_condition: NotRequired[StringConditionDict]
    status_condition: NotRequired[StatusConditionTestCaseSearchCriteriaOrStr]
