from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .test_case_summary import TestCaseSummary, TestCaseSummaryDict


class ListTestCasesResponse(SdkBaseModel):
    test_case_summary_list: Optional[list[TestCaseSummary]] = Field(default=UNSET, alias="TestCaseSummaryList")
    """Information about the tests."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListTestCasesResponseDict(TypedDict):
    test_case_summary_list: NotRequired[list[TestCaseSummaryDict]]
    next_token: NotRequired[str]
