from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .chat_streaming_configuration import ChatStreamingConfiguration, ChatStreamingConfigurationDict


class ContactStartStreamingRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact. This is the identifier of the contact associated with the first interaction with
    the contact center."""

    chat_streaming_configuration: ChatStreamingConfiguration = Field(alias="ChatStreamingConfiguration")
    client_token: str = Field(alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class ContactStartStreamingRequestDict(TypedDict):
    instance_id: str
    contact_id: str
    chat_streaming_configuration: ChatStreamingConfigurationDict
    client_token: str
