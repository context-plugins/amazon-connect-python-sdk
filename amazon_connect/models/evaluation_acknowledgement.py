from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class EvaluationAcknowledgement(SdkBaseModel):
    acknowledged_time: RFC3339DateTime = Field(alias="AcknowledgedTime")
    """When the agent acknowledged the evaluation."""

    acknowledged_by: str = Field(alias="AcknowledgedBy")
    """The agent who acknowledged the evaluation."""

    acknowledger_comment: Optional[str] = Field(default=UNSET, alias="AcknowledgerComment")
    """A comment from the agent when they confirmed they acknowledged the evaluation."""


class EvaluationAcknowledgementDict(TypedDict):
    acknowledged_time: RFC3339DateTime
    acknowledged_by: str
    acknowledger_comment: NotRequired[str]
