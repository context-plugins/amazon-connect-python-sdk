from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_test_case_summary import StatusTestCaseSummaryOrStr


class TestCaseSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the test case."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the test case."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the test case."""

    status: Optional[StatusTestCaseSummaryOrStr] = Field(default=UNSET, alias="Status")
    """The status of the test case."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The time at which the test case was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The region in which the test case was last modified."""


class TestCaseSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusTestCaseSummaryOrStr]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
