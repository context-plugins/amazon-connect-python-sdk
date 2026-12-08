from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldSourceProfileIds(SdkBaseModel):
    account_number: Optional[str] = Field(default=UNSET, alias="AccountNumber")
    """A unique identifier for the account number field to be merged."""

    additional_information: Optional[str] = Field(default=UNSET, alias="AdditionalInformation")
    """A unique identifier for the additional information field to be merged."""

    party_type: Optional[str] = Field(default=UNSET, alias="PartyType")
    """A unique identifier for the party type field to be merged."""

    business_name: Optional[str] = Field(default=UNSET, alias="BusinessName")
    """A unique identifier for the business name field to be merged."""

    first_name: Optional[str] = Field(default=UNSET, alias="FirstName")
    """A unique identifier for the first name field to be merged."""

    middle_name: Optional[str] = Field(default=UNSET, alias="MiddleName")
    """A unique identifier for the middle name field to be merged."""

    last_name: Optional[str] = Field(default=UNSET, alias="LastName")
    """A unique identifier for the last name field to be merged."""

    birth_date: Optional[str] = Field(default=UNSET, alias="BirthDate")
    """A unique identifier for the birthdate field to be merged."""

    gender: Optional[str] = Field(default=UNSET, alias="Gender")
    """A unique identifier for the gender field to be merged."""

    phone_number: Optional[str] = Field(default=UNSET, alias="PhoneNumber")
    """A unique identifier for the phone number field to be merged."""

    mobile_phone_number: Optional[str] = Field(default=UNSET, alias="MobilePhoneNumber")
    """A unique identifier for the mobile phone number field to be merged."""

    home_phone_number: Optional[str] = Field(default=UNSET, alias="HomePhoneNumber")
    """A unique identifier for the home phone number field to be merged."""

    business_phone_number: Optional[str] = Field(default=UNSET, alias="BusinessPhoneNumber")
    """A unique identifier for the business phone number field to be merged."""

    email_address: Optional[str] = Field(default=UNSET, alias="EmailAddress")
    """A unique identifier for the email address field to be merged."""

    personal_email_address: Optional[str] = Field(default=UNSET, alias="PersonalEmailAddress")
    """A unique identifier for the personal email address field to be merged."""

    business_email_address: Optional[str] = Field(default=UNSET, alias="BusinessEmailAddress")
    """A unique identifier for the party type field to be merged."""

    address: Optional[str] = Field(default=UNSET, alias="Address")
    """A unique identifier for the party type field to be merged."""

    shipping_address: Optional[str] = Field(default=UNSET, alias="ShippingAddress")
    """A unique identifier for the shipping address field to be merged."""

    mailing_address: Optional[str] = Field(default=UNSET, alias="MailingAddress")
    """A unique identifier for the mailing address field to be merged."""

    billing_address: Optional[str] = Field(default=UNSET, alias="BillingAddress")
    """A unique identifier for the billing type field to be merged."""

    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """A unique identifier for the attributes field to be merged."""

    profile_type: Optional[str] = Field(default=UNSET, alias="ProfileType")
    """A unique identifier for the profile type field to be merged."""

    engagement_preferences: Optional[str] = Field(default=UNSET, alias="EngagementPreferences")
    """A unique identifier for the engagement preferences field to be merged."""


class FieldSourceProfileIdsDict(TypedDict):
    account_number: NotRequired[str]
    additional_information: NotRequired[str]
    party_type: NotRequired[str]
    business_name: NotRequired[str]
    first_name: NotRequired[str]
    middle_name: NotRequired[str]
    last_name: NotRequired[str]
    birth_date: NotRequired[str]
    gender: NotRequired[str]
    phone_number: NotRequired[str]
    mobile_phone_number: NotRequired[str]
    home_phone_number: NotRequired[str]
    business_phone_number: NotRequired[str]
    email_address: NotRequired[str]
    personal_email_address: NotRequired[str]
    business_email_address: NotRequired[str]
    address: NotRequired[str]
    shipping_address: NotRequired[str]
    mailing_address: NotRequired[str]
    billing_address: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    profile_type: NotRequired[str]
    engagement_preferences: NotRequired[str]
