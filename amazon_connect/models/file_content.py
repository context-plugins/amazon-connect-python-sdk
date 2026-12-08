from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FileContent(SdkBaseModel):
    file_arn: str = Field(alias="fileArn")
    """The Amazon Resource Name (ARN) of a File in Connect Customer."""


class FileContentDict(TypedDict):
    file_arn: str
