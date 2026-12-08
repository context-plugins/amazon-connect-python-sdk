from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LambdaIntegrationSummary(SdkBaseModel):
    function_arn: str = Field(alias="functionArn")


class LambdaIntegrationSummaryDict(TypedDict):
    function_arn: str
