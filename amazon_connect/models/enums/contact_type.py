from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContactType(str, Enum):
    """The contact type used for engagement. For example: HomePhoneNumber, PersonalEmailAddress."""

    PHONE_NUMBER = "PhoneNumber"
    MOBILE_PHONE_NUMBER = "MobilePhoneNumber"
    HOME_PHONE_NUMBER = "HomePhoneNumber"
    BUSINESS_PHONE_NUMBER = "BusinessPhoneNumber"
    EMAIL_ADDRESS = "EmailAddress"
    PERSONAL_EMAIL_ADDRESS = "PersonalEmailAddress"
    BUSINESS_EMAIL_ADDRESS = "BusinessEmailAddress"

    __str__ = str.__str__


ContactTypeOrStr: TypeAlias = Annotated[ContactType | str, open_enum_validator(ContactType)]
