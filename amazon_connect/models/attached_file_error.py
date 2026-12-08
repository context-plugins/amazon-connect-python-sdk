from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttachedFileError(SdkBaseModel):
    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """Status code describing the failure."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """Why the attached file couldn't be retrieved."""

    file_id: Optional[str] = Field(default=UNSET, alias="FileId")
    """The unique identifier of the attached file resource."""


class AttachedFileErrorDict(TypedDict):
    error_code: NotRequired[str]
    error_message: NotRequired[str]
    file_id: NotRequired[str]
