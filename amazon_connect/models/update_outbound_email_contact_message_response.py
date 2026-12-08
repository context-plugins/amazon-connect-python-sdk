from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateOutboundEmailContactMessageResponse(SdkBaseModel):
    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact in this instance of Connect Customer."""


class UpdateOutboundEmailContactMessageResponseDict(TypedDict):
    contact_id: str
