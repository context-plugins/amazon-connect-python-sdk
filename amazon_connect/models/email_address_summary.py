from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmailAddressSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier of the email address associated with the queue."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the email address associated with the queue."""

    is_default_outbound_email: Optional[bool] = Field(default=UNSET, alias="IsDefaultOutboundEmail")
    """Indicates whether this email address is configured as the default outbound email address for the queue. When set
    to true, this email address is used as the default sender for outbound email contacts from this queue."""


class EmailAddressSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    is_default_outbound_email: NotRequired[bool]
