from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.phone_number_country_code import PhoneNumberCountryCodeOrStr
from .enums.phone_number_type import PhoneNumberTypeOrStr
from .phone_number_status import PhoneNumberStatus, PhoneNumberStatusDict


class ClaimedPhoneNumberSummary(SdkBaseModel):
    phone_number_id: Optional[str] = Field(default=UNSET, alias="PhoneNumberId")
    """A unique identifier for the phone number."""

    phone_number_arn: Optional[str] = Field(default=UNSET, alias="PhoneNumberArn")
    """The Amazon Resource Name (ARN) of the phone number."""

    phone_number: Optional[str] = Field(default=UNSET, alias="PhoneNumber")
    """The phone number. Phone numbers are formatted [+] [country code] [subscriber number including area code]."""

    phone_number_country_code: Optional[PhoneNumberCountryCodeOrStr] = Field(
        default=UNSET, alias="PhoneNumberCountryCode"
    )
    """The ISO country code."""

    phone_number_type: Optional[PhoneNumberTypeOrStr] = Field(default=UNSET, alias="PhoneNumberType")
    """The type of phone number."""

    phone_number_description: Optional[str] = Field(default=UNSET, alias="PhoneNumberDescription")
    """The description of the phone number."""

    target_arn: Optional[str] = Field(default=UNSET, alias="TargetArn")
    """The Amazon Resource Name (ARN) for Connect Customer instances or traffic distribution groups that phone number
    inbound traffic is routed through."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The identifier of the Connect Customer instance that phone numbers are claimed to. You can find the instance ID
    in the Amazon Resource Name (ARN) of the instance."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    phone_number_status: Optional[PhoneNumberStatus] = Field(default=UNSET, alias="PhoneNumberStatus")
    source_phone_number_arn: Optional[str] = Field(default=UNSET, alias="SourcePhoneNumberArn")
    """The claimed phone number ARN that was previously imported from the external service, such as Amazon Web Services
    End User Messaging. If it is from Amazon Web Services End User Messaging, it looks like the ARN of the phone number
    that was imported from Amazon Web Services End User Messaging."""


class ClaimedPhoneNumberSummaryDict(TypedDict):
    phone_number_id: NotRequired[str]
    phone_number_arn: NotRequired[str]
    phone_number: NotRequired[str]
    phone_number_country_code: NotRequired[PhoneNumberCountryCodeOrStr]
    phone_number_type: NotRequired[PhoneNumberTypeOrStr]
    phone_number_description: NotRequired[str]
    target_arn: NotRequired[str]
    instance_id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    phone_number_status: NotRequired[PhoneNumberStatusDict]
    source_phone_number_arn: NotRequired[str]
