from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetricsDefinitionsMetadataRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The updated name of the metric."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The updated description of the metric."""


class MetricsDefinitionsMetadataRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
