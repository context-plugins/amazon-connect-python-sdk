from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EventBridgeActionDefinition(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name."""


class EventBridgeActionDefinitionDict(TypedDict):
    name: str
