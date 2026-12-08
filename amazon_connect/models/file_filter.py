from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FileFilter(SdkBaseModel):
    file_arn: Optional[str] = Field(default=UNSET, alias="fileArn")
    """The Amazon Resource Name (ARN) of the file."""


class FileFilterDict(TypedDict):
    file_arn: NotRequired[str]
