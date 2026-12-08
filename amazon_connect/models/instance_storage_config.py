from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.storage_type_amazon_connect_service_operations_api import StorageTypeAmazonConnectServiceOperationsApiOrStr
from .kinesis_firehose_config import KinesisFirehoseConfig, KinesisFirehoseConfigDict
from .kinesis_stream_config import KinesisStreamConfig, KinesisStreamConfigDict
from .kinesis_video_stream_config import KinesisVideoStreamConfig, KinesisVideoStreamConfigDict
from .s3_config import S3Config, S3ConfigDict


class InstanceStorageConfig(SdkBaseModel):
    association_id: Optional[str] = Field(default=UNSET, alias="AssociationId")
    """The existing association identifier that uniquely identifies the resource type and storage config for the given
    instance ID."""

    storage_type: StorageTypeAmazonConnectServiceOperationsApiOrStr = Field(alias="StorageType")
    """A valid storage type."""

    s3_config: Optional[S3Config] = Field(default=UNSET, alias="S3Config")
    kinesis_video_stream_config: Optional[KinesisVideoStreamConfig] = Field(
        default=UNSET, alias="KinesisVideoStreamConfig"
    )
    kinesis_stream_config: Optional[KinesisStreamConfig] = Field(default=UNSET, alias="KinesisStreamConfig")
    kinesis_firehose_config: Optional[KinesisFirehoseConfig] = Field(default=UNSET, alias="KinesisFirehoseConfig")


class InstanceStorageConfigDict(TypedDict):
    association_id: NotRequired[str]
    storage_type: StorageTypeAmazonConnectServiceOperationsApiOrStr
    s3_config: NotRequired[S3ConfigDict]
    kinesis_video_stream_config: NotRequired[KinesisVideoStreamConfigDict]
    kinesis_stream_config: NotRequired[KinesisStreamConfigDict]
    kinesis_firehose_config: NotRequired[KinesisFirehoseConfigDict]
