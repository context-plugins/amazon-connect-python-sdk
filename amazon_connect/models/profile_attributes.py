from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address_dimension import AddressDimension, AddressDimensionDict
from .attribute_dimension import AttributeDimension, AttributeDimensionDict
from .date_dimension import DateDimension, DateDimensionDict
from .extra_length_value_profile_dimension import ExtraLengthValueProfileDimension, ExtraLengthValueProfileDimensionDict
from .profile_dimension import ProfileDimension, ProfileDimensionDict
from .profile_type_dimension import ProfileTypeDimension, ProfileTypeDimensionDict


class ProfileAttributes(SdkBaseModel):
    account_number: Optional[ProfileDimension] = Field(default=UNSET, alias="AccountNumber")
    additional_information: Optional[ExtraLengthValueProfileDimension] = Field(
        default=UNSET, alias="AdditionalInformation"
    )
    first_name: Optional[ProfileDimension] = Field(default=UNSET, alias="FirstName")
    last_name: Optional[ProfileDimension] = Field(default=UNSET, alias="LastName")
    middle_name: Optional[ProfileDimension] = Field(default=UNSET, alias="MiddleName")
    gender_string: Optional[ProfileDimension] = Field(default=UNSET, alias="GenderString")
    party_type_string: Optional[ProfileDimension] = Field(default=UNSET, alias="PartyTypeString")
    birth_date: Optional[DateDimension] = Field(default=UNSET, alias="BirthDate")
    phone_number: Optional[ProfileDimension] = Field(default=UNSET, alias="PhoneNumber")
    business_name: Optional[ProfileDimension] = Field(default=UNSET, alias="BusinessName")
    business_phone_number: Optional[ProfileDimension] = Field(default=UNSET, alias="BusinessPhoneNumber")
    home_phone_number: Optional[ProfileDimension] = Field(default=UNSET, alias="HomePhoneNumber")
    mobile_phone_number: Optional[ProfileDimension] = Field(default=UNSET, alias="MobilePhoneNumber")
    email_address: Optional[ProfileDimension] = Field(default=UNSET, alias="EmailAddress")
    personal_email_address: Optional[ProfileDimension] = Field(default=UNSET, alias="PersonalEmailAddress")
    business_email_address: Optional[ProfileDimension] = Field(default=UNSET, alias="BusinessEmailAddress")
    address: Optional[AddressDimension] = Field(default=UNSET, alias="Address")
    shipping_address: Optional[AddressDimension] = Field(default=UNSET, alias="ShippingAddress")
    mailing_address: Optional[AddressDimension] = Field(default=UNSET, alias="MailingAddress")
    billing_address: Optional[AddressDimension] = Field(default=UNSET, alias="BillingAddress")
    attributes: Optional[dict[str, AttributeDimension]] = Field(default=UNSET, alias="Attributes")
    """A field to describe values to segment on within attributes."""

    profile_type: Optional[ProfileTypeDimension] = Field(default=UNSET, alias="ProfileType")


class ProfileAttributesDict(TypedDict):
    account_number: NotRequired[ProfileDimensionDict]
    additional_information: NotRequired[ExtraLengthValueProfileDimensionDict]
    first_name: NotRequired[ProfileDimensionDict]
    last_name: NotRequired[ProfileDimensionDict]
    middle_name: NotRequired[ProfileDimensionDict]
    gender_string: NotRequired[ProfileDimensionDict]
    party_type_string: NotRequired[ProfileDimensionDict]
    birth_date: NotRequired[DateDimensionDict]
    phone_number: NotRequired[ProfileDimensionDict]
    business_name: NotRequired[ProfileDimensionDict]
    business_phone_number: NotRequired[ProfileDimensionDict]
    home_phone_number: NotRequired[ProfileDimensionDict]
    mobile_phone_number: NotRequired[ProfileDimensionDict]
    email_address: NotRequired[ProfileDimensionDict]
    personal_email_address: NotRequired[ProfileDimensionDict]
    business_email_address: NotRequired[ProfileDimensionDict]
    address: NotRequired[AddressDimensionDict]
    shipping_address: NotRequired[AddressDimensionDict]
    mailing_address: NotRequired[AddressDimensionDict]
    billing_address: NotRequired[AddressDimensionDict]
    attributes: NotRequired[dict[str, AttributeDimensionDict]]
    profile_type: NotRequired[ProfileTypeDimensionDict]
