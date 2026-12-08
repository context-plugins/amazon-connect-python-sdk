from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address import Address, AddressDict
from .engagement_preferences import EngagementPreferences, EngagementPreferencesDict
from .enums.gender import GenderOrStr
from .enums.party_type import PartyTypeOrStr
from .enums.profile_type import ProfileTypeOrStr
from .found_by_key_value import FoundByKeyValue, FoundByKeyValueDict


class Profile(SdkBaseModel):
    profile_id: Optional[str] = Field(default=UNSET, alias="ProfileId")
    """The unique identifier of a customer profile."""

    account_number: Optional[str] = Field(default=UNSET, alias="AccountNumber")
    """An account number that you have assigned to the customer."""

    additional_information: Optional[str] = Field(default=UNSET, alias="AdditionalInformation")
    """Any additional information relevant to the customer’s profile."""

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
    """The customer's phone number, which has not been specified as a mobile, home, or business number."""

    mobile_phone_number: Optional[str] = Field(default=UNSET, alias="MobilePhoneNumber")
    """The customer’s mobile phone number."""

    home_phone_number: Optional[str] = Field(default=UNSET, alias="HomePhoneNumber")
    """The customer’s home phone number."""

    business_phone_number: Optional[str] = Field(default=UNSET, alias="BusinessPhoneNumber")
    """The customer’s home phone number."""

    email_address: Optional[str] = Field(default=UNSET, alias="EmailAddress")
    """The customer’s email address, which has not been specified as a personal or business address."""

    personal_email_address: Optional[str] = Field(default=UNSET, alias="PersonalEmailAddress")
    """The customer’s personal email address."""

    business_email_address: Optional[str] = Field(default=UNSET, alias="BusinessEmailAddress")
    """The customer’s business email address."""

    address: Optional[Address] = Field(default=UNSET, alias="Address")
    shipping_address: Optional[Address] = Field(default=UNSET, alias="ShippingAddress")
    mailing_address: Optional[Address] = Field(default=UNSET, alias="MailingAddress")
    billing_address: Optional[Address] = Field(default=UNSET, alias="BillingAddress")
    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """A key value pair of attributes of a customer profile."""

    found_by_items: Optional[list[FoundByKeyValue]] = Field(default=UNSET, alias="FoundByItems")
    """A list of items used to find a profile returned in a SearchProfiles response. An item is a key-value(s) pair that
    matches an attribute in the profile. If the optional AdditionalSearchKeys parameter was included in the
    SearchProfiles request, the FoundByItems list should be interpreted based on the LogicalOperator used in the
    request: AND - The profile included in the response matched all of the search keys specified in the request. The
    FoundByItems will include all of the key-value(s) pairs that were specified in the request (as this is a requirement
    of AND search logic). OR - The profile incl"""

    party_type_string: Optional[str] = Field(default=UNSET, alias="PartyTypeString")
    """An alternative to PartyType which accepts any string as input."""

    gender_string: Optional[str] = Field(default=UNSET, alias="GenderString")
    """An alternative to Gender which accepts any string as input."""

    profile_type: Optional[ProfileTypeOrStr] = Field(default=UNSET, alias="ProfileType")
    """The type of the profile."""

    engagement_preferences: Optional[EngagementPreferences] = Field(default=UNSET, alias="EngagementPreferences")


class ProfileDict(TypedDict):
    profile_id: NotRequired[str]
    account_number: NotRequired[str]
    additional_information: NotRequired[str]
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
    address: NotRequired[AddressDict]
    shipping_address: NotRequired[AddressDict]
    mailing_address: NotRequired[AddressDict]
    billing_address: NotRequired[AddressDict]
    attributes: NotRequired[dict[str, str]]
    found_by_items: NotRequired[list[FoundByKeyValueDict]]
    party_type_string: NotRequired[str]
    gender_string: NotRequired[str]
    profile_type: NotRequired[ProfileTypeOrStr]
    engagement_preferences: NotRequired[EngagementPreferencesDict]
