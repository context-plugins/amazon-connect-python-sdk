from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_matching_model import AttributeMatchingModelOrStr


class AttributeTypesSelector(SdkBaseModel):
    attribute_matching_model: AttributeMatchingModelOrStr = Field(alias="AttributeMatchingModel")
    """Configures the AttributeMatchingModel, you can either choose ONE_TO_ONE or MANY_TO_MANY."""

    address: Optional[list[str]] = Field(default=UNSET, alias="Address")
    """The Address type. You can choose from Address, BusinessAddress, MaillingAddress, and ShippingAddress. You only
    can use the Address type in the MatchingRule. For example, if you want to match profile based on
    BusinessAddress.City or MaillingAddress.City, you need to choose the BusinessAddress and the MaillingAddress to
    represent the Address type and specify the Address.City on the matching rule."""

    phone_number: Optional[list[str]] = Field(default=UNSET, alias="PhoneNumber")
    """The PhoneNumber type. You can choose from PhoneNumber, HomePhoneNumber, and MobilePhoneNumber. You only can use
    the PhoneNumber type in the MatchingRule. For example, if you want to match a profile based on Phone or HomePhone,
    you need to choose the Phone and the HomePhone to represent the PhoneNumber type and only specify the PhoneNumber on
    the matching rule."""

    email_address: Optional[list[str]] = Field(default=UNSET, alias="EmailAddress")
    """The Email type. You can choose from EmailAddress, BusinessEmailAddress and PersonalEmailAddress. You only can use
    the EmailAddress type in the MatchingRule. For example, if you want to match profile based on PersonalEmailAddress
    or BusinessEmailAddress, you need to choose the PersonalEmailAddress and the BusinessEmailAddress to represent the
    EmailAddress type and only specify the EmailAddress on the matching rule."""


class AttributeTypesSelectorDict(TypedDict):
    attribute_matching_model: AttributeMatchingModelOrStr
    address: NotRequired[list[str]]
    phone_number: NotRequired[list[str]]
    email_address: NotRequired[list[str]]
