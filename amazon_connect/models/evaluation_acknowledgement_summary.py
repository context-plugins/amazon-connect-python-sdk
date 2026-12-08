from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class EvaluationAcknowledgementSummary(SdkBaseModel):
    acknowledged_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AcknowledgedTime")
    """The time when an agent acknowledged the evaluation."""

    acknowledged_by: Optional[str] = Field(default=UNSET, alias="AcknowledgedBy")
    """The agent who acknowledged the evaluation."""

    acknowledger_comment: Optional[str] = Field(default=UNSET, alias="AcknowledgerComment")
    """A comment from the agent when they confirmed they acknowledged the evaluation."""


class EvaluationAcknowledgementSummaryDict(TypedDict):
    acknowledged_time: NotRequired[RFC3339DateTime]
    acknowledged_by: NotRequired[str]
    acknowledger_comment: NotRequired[str]
