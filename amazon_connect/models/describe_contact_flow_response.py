from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_flow import ContactFlow, ContactFlowDict


class DescribeContactFlowResponse(SdkBaseModel):
    contact_flow: Optional[ContactFlow] = Field(default=UNSET, alias="ContactFlow")


class DescribeContactFlowResponseDict(TypedDict):
    contact_flow: NotRequired[ContactFlowDict]
