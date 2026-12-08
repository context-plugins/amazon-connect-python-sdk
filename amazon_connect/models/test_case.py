from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_test_case import StatusTestCaseOrStr
from .test_case_entry_point import TestCaseEntryPoint, TestCaseEntryPointDict


class TestCase(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the test case."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the test case."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the test case."""

    content: Optional[str] = Field(default=UNSET, alias="Content")
    """The JSON string that represents the content of the test."""

    entry_point: Optional[TestCaseEntryPoint] = Field(default=UNSET, alias="EntryPoint")
    initialization_data: Optional[str] = Field(default=UNSET, alias="InitializationData")
    """Defines the test attributes for precise data representation. The value must be a valid JSON string."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the test case."""

    status: Optional[StatusTestCaseOrStr] = Field(default=UNSET, alias="Status")
    """Indicates the test status as either SAVED or PUBLISHED."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The time at which the test case was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The region in which the test case was last modified."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""

    test_case_sha256: Optional[str] = Field(default=UNSET, alias="TestCaseSha256")
    """The SHA256 hash of the test case content."""


class TestCaseDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    content: NotRequired[str]
    entry_point: NotRequired[TestCaseEntryPointDict]
    initialization_data: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusTestCaseOrStr]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    test_case_sha256: NotRequired[str]
