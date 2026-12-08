from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PhoneNumberRequest(SdkBaseModel):
    target_arn: Optional[str] = Field(default=UNSET, alias="TargetArn")
    """The Amazon Resource Name (ARN) for Connect Customer instances or traffic distribution groups that phone number
    inbound traffic is routed through. You must enter InstanceId or TargetArn."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The identifier of the Connect Customer instance that phone numbers are claimed to. You can find the instance ID
    in the Amazon Resource Name (ARN) of the instance. You must enter InstanceId or TargetArn."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class PhoneNumberRequestDict(TypedDict):
    target_arn: NotRequired[str]
    instance_id: NotRequired[str]
    client_token: NotRequired[str]
