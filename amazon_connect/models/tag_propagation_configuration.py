from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagPropagationConfiguration(SdkBaseModel):
    resource_type: str = Field(alias="resourceType")
    """Supported resource types for tag propagation. Determines which resources will receive automatically propagated
    tags."""

    tag_map: dict[str, str] = Field(alias="tagMap")
    """The tags that will be applied to the created resource."""


class TagPropagationConfigurationDict(TypedDict):
    resource_type: str
    tag_map: dict[str, str]
