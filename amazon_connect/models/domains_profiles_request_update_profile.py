from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .engagement_preferences import EngagementPreferences, EngagementPreferencesDict
from .enums.gender import GenderOrStr
from .enums.party_type import PartyTypeOrStr
from .enums.profile_type_domains_profiles_request import ProfileTypeDomainsProfilesRequestOrStr
from .update_address import UpdateAddress, UpdateAddressDict


class DomainsProfilesRequestUpdateProfile(SdkBaseModel):
    profile_id: str = Field(alias="ProfileId")
    """The unique identifier of a customer profile."""

    additional_information: Optional[str] = Field(default=UNSET, alias="AdditionalInformation")
    """Any additional information relevant to the customer’s profile."""

    account_number: Optional[str] = Field(default=UNSET, alias="AccountNumber")
    """An account number that you have assigned to the customer."""

    party_type: Optional[PartyTypeOrStr] = Field(default=UNSET, alias="PartyType")
    """The type of profile used to describe the customer."""

    business_name: Optional[str] = Field(default=UNSET, alias="BusinessName")
    """The name of the customer’s business."""

    first_name: Optional[str] = Field(default=UNSET, alias="FirstName")
    """The customer’s first name."""

    middle_name: Optional[str] = Field(default=UNSET, alias="MiddleName")
    """The customer’s middle name."""

    last_name: Optional[str] = Field(default=UNSET, alias="LastName")
    """The customer’s last name."""

    birth_date: Optional[str] = Field(default=UNSET, alias="BirthDate")
    """The customer’s birth date."""

    gender: Optional[GenderOrStr] = Field(default=UNSET, alias="Gender")
    """The gender with which the customer identifies."""

    phone_number: Optional[str] = Field(default=UNSET, alias="PhoneNumber")
    """The customer’s phone number, which has not been specified as a mobile, home, or business number."""

    mobile_phone_number: Optional[str] = Field(default=UNSET, alias="MobilePhoneNumber")
    """The customer’s mobile phone number."""

    home_phone_number: Optional[str] = Field(default=UNSET, alias="HomePhoneNumber")
    """The customer’s home phone number."""

    business_phone_number: Optional[str] = Field(default=UNSET, alias="BusinessPhoneNumber")
    """The customer’s business phone number."""

    email_address: Optional[str] = Field(default=UNSET, alias="EmailAddress")
    """The customer’s email address, which has not been specified as a personal or business address."""

    personal_email_address: Optional[str] = Field(default=UNSET, alias="PersonalEmailAddress")
    """The customer’s personal email address."""

    business_email_address: Optional[str] = Field(default=UNSET, alias="BusinessEmailAddress")
    """The customer’s business email address."""

    address: Optional[UpdateAddress] = Field(default=UNSET, alias="Address")
    shipping_address: Optional[UpdateAddress] = Field(default=UNSET, alias="ShippingAddress")
    mailing_address: Optional[UpdateAddress] = Field(default=UNSET, alias="MailingAddress")
    billing_address: Optional[UpdateAddress] = Field(default=UNSET, alias="BillingAddress")
    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """A key value pair of attributes of a customer profile."""

    party_type_string: Optional[str] = Field(default=UNSET, alias="PartyTypeString")
    """An alternative to PartyType which accepts any string as input."""

    gender_string: Optional[str] = Field(default=UNSET, alias="GenderString")
    """An alternative to Gender which accepts any string as input."""

    profile_type: Optional[ProfileTypeDomainsProfilesRequestOrStr] = Field(default=UNSET, alias="ProfileType")
    """Determines the type of the profile."""

    engagement_preferences: Optional[EngagementPreferences] = Field(default=UNSET, alias="EngagementPreferences")


class DomainsProfilesRequestUpdateProfileDict(TypedDict):
    profile_id: str
    additional_information: NotRequired[str]
    account_number: NotRequired[str]
    party_type: NotRequired[PartyTypeOrStr]
    business_name: NotRequired[str]
    first_name: NotRequired[str]
    middle_name: NotRequired[str]
    last_name: NotRequired[str]
    birth_date: NotRequired[str]
    gender: NotRequired[GenderOrStr]
    phone_number: NotRequired[str]
    mobile_phone_number: NotRequired[str]
    home_phone_number: NotRequired[str]
    business_phone_number: NotRequired[str]
    email_address: NotRequired[str]
    personal_email_address: NotRequired[str]
    business_email_address: NotRequired[str]
    address: NotRequired[UpdateAddressDict]
    shipping_address: NotRequired[UpdateAddressDict]
    mailing_address: NotRequired[UpdateAddressDict]
    billing_address: NotRequired[UpdateAddressDict]
    attributes: NotRequired[dict[str, str]]
    party_type_string: NotRequired[str]
    gender_string: NotRequired[str]
    profile_type: NotRequired[ProfileTypeDomainsProfilesRequestOrStr]
    engagement_preferences: NotRequired[EngagementPreferencesDict]
