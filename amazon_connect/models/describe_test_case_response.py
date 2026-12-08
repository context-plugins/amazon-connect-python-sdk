from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .test_case import TestCase, TestCaseDict


class DescribeTestCaseResponse(SdkBaseModel):
    test_case: Optional[TestCase] = Field(default=UNSET, alias="TestCase")


class DescribeTestCaseResponseDict(TypedDict):
    test_case: NotRequired[TestCaseDict]
