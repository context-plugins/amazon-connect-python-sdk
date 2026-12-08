from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactTransferRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact in this instance of Connect Customer."""

    queue_id: Optional[str] = Field(default=UNSET, alias="QueueId")
    """The identifier for the queue."""

    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The identifier for the user. This can be the ID or the ARN of the user."""

    contact_flow_id: str = Field(alias="ContactFlowId")
    """The identifier of the flow."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class ContactTransferRequestDict(TypedDict):
    instance_id: str
    contact_id: str
    queue_id: NotRequired[str]
    user_id: NotRequired[str]
    contact_flow_id: str
    client_token: NotRequired[str]
