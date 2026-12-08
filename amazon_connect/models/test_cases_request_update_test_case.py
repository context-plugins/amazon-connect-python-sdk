from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_test_cases_request import StatusTestCasesRequestOrStr
from .test_case_entry_point import TestCaseEntryPoint, TestCaseEntryPointDict


class TestCasesRequestUpdateTestCase(SdkBaseModel):
    content: Optional[str] = Field(default=UNSET, alias="Content")
    """The JSON string that represents the content of the test."""

    entry_point: Optional[TestCaseEntryPoint] = Field(default=UNSET, alias="EntryPoint")
    initialization_data: Optional[str] = Field(default=UNSET, alias="InitializationData")
    """Defines the test attributes for precise data representation."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the test case."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the test case."""

    status: Optional[StatusTestCasesRequestOrStr] = Field(default=UNSET, alias="Status")
    """Indicates the test status as either SAVED or PUBLISHED. The PUBLISHED status will initiate validation on the
    content. The SAVED status does not initiate validation of the content."""


class TestCasesRequestUpdateTestCaseDict(TypedDict):
    content: NotRequired[str]
    entry_point: NotRequired[TestCaseEntryPointDict]
    initialization_data: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusTestCasesRequestOrStr]
