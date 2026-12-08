from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .encryption_config import EncryptionConfig, EncryptionConfigDict


class KinesisVideoStreamConfig(SdkBaseModel):
    prefix: str = Field(alias="Prefix")
    """The prefix of the video stream."""

    retention_period_hours: int = Field(alias="RetentionPeriodHours")
    """The number of hours data is retained in the stream. Kinesis Video Streams retains the data in a data store that
    is associated with the stream. The default value is 0, indicating that the stream does not persist data."""

    encryption_config: EncryptionConfig = Field(alias="EncryptionConfig")


class KinesisVideoStreamConfigDict(TypedDict):
    prefix: str
    retention_period_hours: int
    encryption_config: EncryptionConfigDict
