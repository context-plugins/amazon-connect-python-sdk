from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactFlowModulesVersionRequest(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the flow module version."""

    flow_module_content_sha256: Optional[str] = Field(default=UNSET, alias="FlowModuleContentSha256")
    """Indicates the checksum value of the flow module content."""


class ContactFlowModulesVersionRequestDict(TypedDict):
    description: NotRequired[str]
    flow_module_content_sha256: NotRequired[str]
