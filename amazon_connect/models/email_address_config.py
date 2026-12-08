from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EmailAddressConfig(SdkBaseModel):
    email_address_id: str = Field(alias="EmailAddressId")
    """The identifier of the email address that should be associated with the queue. This email address must already
    exist in the Connect Customer instance and will be used to route incoming email contacts to the specified queue."""


class EmailAddressConfigDict(TypedDict):
    email_address_id: str
