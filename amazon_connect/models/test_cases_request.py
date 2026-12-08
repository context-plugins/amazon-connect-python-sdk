from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_test_cases_request import StatusTestCasesRequestOrStr
from .test_case_entry_point import TestCaseEntryPoint, TestCaseEntryPointDict


class TestCasesRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the test."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the test."""

    content: str = Field(alias="Content")
    """The JSON string that represents the content of the test."""

    entry_point: Optional[TestCaseEntryPoint] = Field(default=UNSET, alias="EntryPoint")
    initialization_data: Optional[str] = Field(default=UNSET, alias="InitializationData")
    """Defines the initial custom attributes for your test."""

    status: Optional[StatusTestCasesRequestOrStr] = Field(default=UNSET, alias="Status")
    """Indicates the test status as either SAVED or PUBLISHED. The PUBLISHED status will initiate validation on the
    content. The SAVED status does not initiate validation of the content."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class TestCasesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    content: str
    entry_point: NotRequired[TestCaseEntryPointDict]
    initialization_data: NotRequired[str]
    status: NotRequired[StatusTestCasesRequestOrStr]
    tags: NotRequired[dict[str, str]]
