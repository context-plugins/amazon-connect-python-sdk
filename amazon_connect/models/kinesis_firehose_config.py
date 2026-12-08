from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KinesisFirehoseConfig(SdkBaseModel):
    firehose_arn: str = Field(alias="FirehoseArn")
    """The Amazon Resource Name (ARN) of the delivery stream."""


class KinesisFirehoseConfigDict(TypedDict):
    firehose_arn: str
