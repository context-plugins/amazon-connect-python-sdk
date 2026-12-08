from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataIntegrationsRequestUpdateDataIntegration(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the DataIntegration."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the DataIntegration."""


class DataIntegrationsRequestUpdateDataIntegrationDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
