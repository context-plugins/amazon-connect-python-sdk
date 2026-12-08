from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceLambdaFunctionRequest(SdkBaseModel):
    function_arn: str = Field(alias="FunctionArn")
    """The Amazon Resource Name (ARN) for the Lambda function being associated. Maximum number of characters allowed is
    140."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class InstanceLambdaFunctionRequestDict(TypedDict):
    function_arn: str
    client_token: NotRequired[str]
