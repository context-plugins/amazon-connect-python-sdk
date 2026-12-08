from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PhoneNumberImportRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    source_phone_number_arn: str = Field(alias="SourcePhoneNumberArn")
    """The claimed phone number ARN being imported from the external service, such as Amazon Web Services End User
    Messaging. If it is from Amazon Web Services End User Messaging, it looks like the ARN of the phone number to import
    from Amazon Web Services End User Messaging."""

    phone_number_description: Optional[str] = Field(default=UNSET, alias="PhoneNumberDescription")
    """The description of the phone number."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class PhoneNumberImportRequestDict(TypedDict):
    instance_id: str
    source_phone_number_arn: str
    phone_number_description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
