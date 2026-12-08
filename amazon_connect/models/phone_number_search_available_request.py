from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.phone_number_country_code import PhoneNumberCountryCodeOrStr
from .enums.phone_number_type import PhoneNumberTypeOrStr


class PhoneNumberSearchAvailableRequest(SdkBaseModel):
    target_arn: Optional[str] = Field(default=UNSET, alias="TargetArn")
    """The Amazon Resource Name (ARN) for Connect Customer instances or traffic distribution groups that phone number
    inbound traffic is routed through. You must enter InstanceId or TargetArn."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The identifier of the Connect Customer instance that phone numbers are claimed to. You can find the instance ID
    in the Amazon Resource Name (ARN) of the instance. You must enter InstanceId or TargetArn."""

    phone_number_country_code: PhoneNumberCountryCodeOrStr = Field(alias="PhoneNumberCountryCode")
    """The ISO country code."""

    phone_number_type: PhoneNumberTypeOrStr = Field(alias="PhoneNumberType")
    """The type of phone number."""

    phone_number_prefix: Optional[str] = Field(default=UNSET, alias="PhoneNumberPrefix")
    """The prefix of the phone number. If provided, it must contain + as part of the country code."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""


class PhoneNumberSearchAvailableRequestDict(TypedDict):
    target_arn: NotRequired[str]
    instance_id: NotRequired[str]
    phone_number_country_code: PhoneNumberCountryCodeOrStr
    phone_number_type: PhoneNumberTypeOrStr
    phone_number_prefix: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
