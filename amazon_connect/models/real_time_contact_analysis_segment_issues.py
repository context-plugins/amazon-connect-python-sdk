from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .real_time_contact_analysis_issue_detected import (
    RealTimeContactAnalysisIssueDetected,
    RealTimeContactAnalysisIssueDetectedDict,
)


class RealTimeContactAnalysisSegmentIssues(SdkBaseModel):
    issues_detected: list[RealTimeContactAnalysisIssueDetected] = Field(alias="IssuesDetected")
    """List of the issues detected."""


class RealTimeContactAnalysisSegmentIssuesDict(TypedDict):
    issues_detected: list[RealTimeContactAnalysisIssueDetectedDict]
