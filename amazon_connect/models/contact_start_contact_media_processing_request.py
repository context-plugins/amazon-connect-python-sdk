from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.failure_mode import FailureModeOrStr


class ContactStartContactMediaProcessingRequest(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    contact_id: Optional[str] = Field(default=UNSET, alias="ContactId")
    """The identifier of the contact."""

    processor_arn: Optional[str] = Field(default=UNSET, alias="ProcessorArn")
    """The Amazon Resource Name (ARN) of the Lambda processor. You can find the Amazon Resource Name of the lambda in
    the lambda console."""

    failure_mode: Optional[FailureModeOrStr] = Field(default=UNSET, alias="FailureMode")
    """The desired behavior for failed message processing."""


class ContactStartContactMediaProcessingRequestDict(TypedDict):
    instance_id: NotRequired[str]
    contact_id: NotRequired[str]
    processor_arn: NotRequired[str]
    failure_mode: NotRequired[FailureModeOrStr]
