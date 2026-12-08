from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attached_file import AttachedFile, AttachedFileDict
from .attached_file_error import AttachedFileError, AttachedFileErrorDict


class BatchGetAttachedFileMetadataResponse(SdkBaseModel):
    files: Optional[list[AttachedFile]] = Field(default=UNSET, alias="Files")
    """List of attached files that were successfully retrieved."""

    errors: Optional[list[AttachedFileError]] = Field(default=UNSET, alias="Errors")
    """List of errors of attached files that could not be retrieved."""


class BatchGetAttachedFileMetadataResponseDict(TypedDict):
    files: NotRequired[list[AttachedFileDict]]
    errors: NotRequired[list[AttachedFileErrorDict]]
