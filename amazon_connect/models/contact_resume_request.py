from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactResumeRequest(SdkBaseModel):
    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact."""

    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the instance."""

    contact_flow_id: Optional[str] = Field(default=UNSET, alias="ContactFlowId")
    """The identifier of the flow."""


class ContactResumeRequestDict(TypedDict):
    contact_id: str
    instance_id: str
    contact_flow_id: NotRequired[str]
