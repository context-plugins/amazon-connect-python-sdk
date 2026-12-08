from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DomainsSegmentStreamsRequest(SdkBaseModel):
    destination_arn: str = Field(alias="DestinationArn")
    """The Amazon Resource Name (ARN) of the Amazon Kinesis data stream to deliver segment membership events to. For
    example, arn:aws:kinesis:region:account-id:stream/stream-name."""

    destination_role_arn: str = Field(alias="DestinationRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that allows Customer Profiles service principal to assume the role
    for conducting AWS Key Management Service (KMS) and Amazon Kinesis operations. The role must grant the following
    Amazon Kinesis permissions to deliver segment membership events to the stream: kinesis:PutRecord kinesis:PutRecords
    kinesis:DescribeStream"""


class DomainsSegmentStreamsRequestDict(TypedDict):
    destination_arn: str
    destination_role_arn: str
