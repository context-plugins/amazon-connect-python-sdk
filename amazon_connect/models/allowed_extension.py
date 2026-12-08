from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AllowedExtension(SdkBaseModel):
    extension: str = Field(alias="Extension")
    """The file extension. The extension must be between 1 and 10 characters and can contain only alphanumeric
    characters, hyphens, and underscores."""


class AllowedExtensionDict(TypedDict):
    extension: str
