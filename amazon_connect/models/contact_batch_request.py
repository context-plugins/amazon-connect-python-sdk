from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_data_request import ContactDataRequest, ContactDataRequestDict


class ContactBatchRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    contact_data_request_list: list[ContactDataRequest] = Field(alias="ContactDataRequestList")
    """List of individual contact requests."""


class ContactBatchRequestDict(TypedDict):
    client_token: NotRequired[str]
    contact_data_request_list: list[ContactDataRequestDict]
