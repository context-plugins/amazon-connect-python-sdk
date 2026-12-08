from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AttachedFilesRequest(SdkBaseModel):
    file_ids: list[str] = Field(alias="FileIds")
    """The unique identifiers of the attached file resource."""


class AttachedFilesRequestDict(TypedDict):
    file_ids: list[str]
