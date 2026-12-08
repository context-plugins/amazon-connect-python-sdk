from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EmailAttachment(SdkBaseModel):
    file_name: str = Field(alias="FileName")
    """A case-sensitive name of the attached file being uploaded."""

    s3_url: str = Field(alias="S3Url")
    """The pre-signed URLs for the S3 bucket where the email attachment is stored."""


class EmailAttachmentDict(TypedDict):
    file_name: str
    s3_url: str
