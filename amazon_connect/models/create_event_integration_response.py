from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateEventIntegrationResponse(SdkBaseModel):
    event_integration_arn: Optional[str] = Field(default=UNSET, alias="EventIntegrationArn")
    """The Amazon Resource Name (ARN) of the event integration."""


class CreateEventIntegrationResponseDict(TypedDict):
    event_integration_arn: NotRequired[str]
