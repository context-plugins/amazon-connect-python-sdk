from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SubmitContactEvaluationResponse(SdkBaseModel):
    evaluation_id: str = Field(alias="EvaluationId")
    """A unique identifier for the contact evaluation."""

    evaluation_arn: str = Field(alias="EvaluationArn")
    """The Amazon Resource Name (ARN) for the contact evaluation resource."""


class SubmitContactEvaluationResponseDict(TypedDict):
    evaluation_id: str
    evaluation_arn: str
