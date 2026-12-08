from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InputDataConfig(SdkBaseModel):
    s3_uri: str = Field(alias="S3Uri")
    """The S3 location for the input manifest file that contains the list of individual enrollment or registration job
    requests."""


class InputDataConfigDict(TypedDict):
    s3_uri: str
