from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateTestCaseResponse(SdkBaseModel):
    test_case_id: Optional[str] = Field(default=UNSET, alias="TestCaseId")
    """The identifier of the test."""

    test_case_arn: Optional[str] = Field(default=UNSET, alias="TestCaseArn")
    """The Amazon Resource Name (ARN) of the test."""


class CreateTestCaseResponseDict(TypedDict):
    test_case_id: NotRequired[str]
    test_case_arn: NotRequired[str]
