from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PhoneNumberClaimRequest(SdkBaseModel):
    target_arn: Optional[str] = Field(default=UNSET, alias="TargetArn")
    """The Amazon Resource Name (ARN) for Connect Customer instances or traffic distribution groups that phone number
    inbound traffic is routed through. You must enter InstanceId or TargetArn."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The identifier of the Connect Customer instance that phone numbers are claimed to. You can find the instance ID
    in the Amazon Resource Name (ARN) of the instance. You must enter InstanceId or TargetArn."""

    phone_number: str = Field(alias="PhoneNumber")
    """The phone number you want to claim. Phone numbers are formatted [+] [country code] [subscriber number including
    area code]."""

    phone_number_description: Optional[str] = Field(default=UNSET, alias="PhoneNumberDescription")
    """The description of the phone number."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs. Pattern: ^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$"""


class PhoneNumberClaimRequestDict(TypedDict):
    target_arn: NotRequired[str]
    instance_id: NotRequired[str]
    phone_number: str
    phone_number_description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
