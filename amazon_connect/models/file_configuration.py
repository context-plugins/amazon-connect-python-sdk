from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FileConfiguration(SdkBaseModel):
    folders: list[str] = Field(alias="Folders")
    """Identifiers for the source folders to pull all files from recursively."""

    filters: Optional[dict[str, Any]] = Field(default=UNSET, alias="Filters")
    """Restrictions for what files should be pulled from the source."""


class FileConfigurationDict(TypedDict):
    folders: list[str]
    filters: NotRequired[dict[str, Any]]
