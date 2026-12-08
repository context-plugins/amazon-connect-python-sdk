from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContactField(str, Enum):
    CUSTOMER_ENDPOINT = "CUSTOMER_ENDPOINT"
    ADDITIONAL_EMAIL_RECIPIENTS = "ADDITIONAL_EMAIL_RECIPIENTS"
    EMAIL_SUBJECT = "EMAIL_SUBJECT"

    __str__ = str.__str__


ContactFieldOrStr: TypeAlias = Annotated[ContactField | str, open_enum_validator(ContactField)]
