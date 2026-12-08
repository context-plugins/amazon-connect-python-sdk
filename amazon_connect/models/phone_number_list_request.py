from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.phone_number_country_code_phone_number_list_request import PhoneNumberCountryCodePhoneNumberListRequestOrStr
from .enums.phone_number_type_phone_number_list_request import PhoneNumberTypePhoneNumberListRequestOrStr


class PhoneNumberListRequest(SdkBaseModel):
    target_arn: Optional[str] = Field(default=UNSET, alias="TargetArn")
    """The Amazon Resource Name (ARN) for Connect Customer instances or traffic distribution groups that phone number
    inbound traffic is routed through. If both TargetArn and InstanceId input are not provided, this API lists numbers
    claimed to all the Connect Customer instances belonging to your account in the same Amazon Web Services Region as
    the request."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The identifier of the Connect Customer instance that phone numbers are claimed to. You can find the instance ID
    in the Amazon Resource Name (ARN) of the instance. If both TargetArn and InstanceId are not provided, this API lists
    numbers claimed to all the Connect Customer instances belonging to your account in the same Amazon Web Services
    Region as the request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    phone_number_country_codes: Optional[list[PhoneNumberCountryCodePhoneNumberListRequestOrStr]] = Field(
        default=UNSET, alias="PhoneNumberCountryCodes"
    )
    """The ISO country code."""

    phone_number_types: Optional[list[PhoneNumberTypePhoneNumberListRequestOrStr]] = Field(
        default=UNSET, alias="PhoneNumberTypes"
    )
    """The type of phone number."""

    phone_number_prefix: Optional[str] = Field(default=UNSET, alias="PhoneNumberPrefix")
    """The prefix of the phone number. If provided, it must contain + as part of the country code."""


class PhoneNumberListRequestDict(TypedDict):
    target_arn: NotRequired[str]
    instance_id: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    phone_number_country_codes: NotRequired[list[PhoneNumberCountryCodePhoneNumberListRequestOrStr]]
    phone_number_types: NotRequired[list[PhoneNumberTypePhoneNumberListRequestOrStr]]
    phone_number_prefix: NotRequired[str]
