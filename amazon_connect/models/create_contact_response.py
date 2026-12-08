from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateContactResponse(SdkBaseModel):
    contact_id: Optional[str] = Field(default=UNSET, alias="ContactId")
    """The identifier of the contact in this instance of Connect Customer."""

    contact_arn: Optional[str] = Field(default=UNSET, alias="ContactArn")
    """The Amazon Resource Name (ARN) of the created contact."""


class CreateContactResponseDict(TypedDict):
    contact_id: NotRequired[str]
    contact_arn: NotRequired[str]
