from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .test_case import TestCase, TestCaseDict


class SearchTestCasesResponse(SdkBaseModel):
    test_cases: Optional[list[TestCase]] = Field(default=UNSET, alias="TestCases")
    """Information about the test cases."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total number of test cases which matched your search query."""


class SearchTestCasesResponseDict(TypedDict):
    test_cases: NotRequired[list[TestCaseDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]
