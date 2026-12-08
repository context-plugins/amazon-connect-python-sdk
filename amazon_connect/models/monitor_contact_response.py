from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MonitorContactResponse(SdkBaseModel):
    contact_id: Optional[str] = Field(default=UNSET, alias="ContactId")
    """The identifier of the contact."""

    contact_arn: Optional[str] = Field(default=UNSET, alias="ContactArn")
    """The ARN of the contact."""


class MonitorContactResponseDict(TypedDict):
    contact_id: NotRequired[str]
    contact_arn: NotRequired[str]
