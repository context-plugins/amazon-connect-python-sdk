from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventIntegrationsRequestUpdateEventIntegration(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the event integration."""


class EventIntegrationsRequestUpdateEventIntegrationDict(TypedDict):
    description: NotRequired[str]
