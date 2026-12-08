from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KinesisStreamConfig(SdkBaseModel):
    stream_arn: str = Field(alias="StreamArn")
    """The Amazon Resource Name (ARN) of the data stream."""


class KinesisStreamConfigDict(TypedDict):
    stream_arn: str
