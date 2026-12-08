from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LambdaIntegrationIdentifier(SdkBaseModel):
    function_arn: str = Field(alias="functionArn")


class LambdaIntegrationIdentifierDict(TypedDict):
    function_arn: str
