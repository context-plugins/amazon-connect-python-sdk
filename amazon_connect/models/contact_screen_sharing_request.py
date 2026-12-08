from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactScreenSharingRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact in this instance of Connect Customer."""


class ContactScreenSharingRequestDict(TypedDict):
    client_token: NotRequired[str]
    instance_id: str
    contact_id: str
