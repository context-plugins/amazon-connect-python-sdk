from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactFlowModuleVersionSummary(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the flow module version."""

    version_description: Optional[str] = Field(default=UNSET, alias="VersionDescription")
    """The description of the flow module version."""

    version: Optional[int] = Field(default=UNSET, alias="Version")
    """The version of the flow module."""


class ContactFlowModuleVersionSummaryDict(TypedDict):
    arn: NotRequired[str]
    version_description: NotRequired[str]
    version: NotRequired[int]
