from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StorageTypeAmazonConnectServiceOperationsApi(str, Enum):
    """A valid storage type."""

    S3 = "S3"
    KINESIS_VIDEO_STREAM = "KINESIS_VIDEO_STREAM"
    KINESIS_STREAM = "KINESIS_STREAM"
    KINESIS_FIREHOSE = "KINESIS_FIREHOSE"

    __str__ = str.__str__


StorageTypeAmazonConnectServiceOperationsApiOrStr: TypeAlias = Annotated[
    StorageTypeAmazonConnectServiceOperationsApi | str,
    open_enum_validator(StorageTypeAmazonConnectServiceOperationsApi),
]
