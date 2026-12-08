from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LambdaIntegrationConfig(SdkBaseModel):
    function_arn: str = Field(alias="functionArn")


class LambdaIntegrationConfigDict(TypedDict):
    function_arn: str
