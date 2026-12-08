from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ChatStreamingConfiguration(SdkBaseModel):
    streaming_endpoint_arn: str = Field(alias="StreamingEndpointArn")
    """The Amazon Resource Name (ARN) of the standard Amazon SNS topic. The Amazon Resource Name (ARN) of the streaming
    endpoint that is used to publish real-time message streaming for chat conversations."""


class ChatStreamingConfigurationDict(TypedDict):
    streaming_endpoint_arn: str
