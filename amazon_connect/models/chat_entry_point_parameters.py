from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ChatEntryPointParameters(SdkBaseModel):
    flow_id: Optional[str] = Field(default=UNSET, alias="FlowId")
    """The flow identifier for the test."""


class ChatEntryPointParametersDict(TypedDict):
    flow_id: NotRequired[str]
