from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .allowed_extension import AllowedExtension, AllowedExtensionDict


class ExtensionConfiguration(SdkBaseModel):
    allowed_extensions: list[AllowedExtension] = Field(alias="AllowedExtensions")
    """The list of allowed file extensions."""


class ExtensionConfigurationDict(TypedDict):
    allowed_extensions: list[AllowedExtensionDict]
