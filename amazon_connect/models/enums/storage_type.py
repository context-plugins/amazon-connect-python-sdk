from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StorageType(str, Enum):
    """Where the recording/transcript is stored."""

    S3 = "S3"
    KINESIS_VIDEO_STREAM = "KINESIS_VIDEO_STREAM"
    KINESIS_STREAM = "KINESIS_STREAM"
    KINESIS_FIREHOSE = "KINESIS_FIREHOSE"

    __str__ = str.__str__


StorageTypeOrStr: TypeAlias = Annotated[StorageType | str, open_enum_validator(StorageType)]
