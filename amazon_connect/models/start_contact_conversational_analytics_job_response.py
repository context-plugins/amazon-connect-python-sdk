from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartContactConversationalAnalyticsJobResponse(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The identifier of the Connect Customer instance."""

    contact_id: Optional[str] = Field(default=UNSET, alias="ContactId")
    """The identifier of the contact."""


class StartContactConversationalAnalyticsJobResponseDict(TypedDict):
    instance_id: NotRequired[str]
    contact_id: NotRequired[str]
