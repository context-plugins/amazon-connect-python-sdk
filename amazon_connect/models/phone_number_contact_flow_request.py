from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PhoneNumberContactFlowRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    contact_flow_id: str = Field(alias="ContactFlowId")
    """The identifier of the flow."""


class PhoneNumberContactFlowRequestDict(TypedDict):
    instance_id: str
    contact_flow_id: str
