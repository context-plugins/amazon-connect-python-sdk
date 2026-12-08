from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReferenceType(str, Enum):
    URL = "URL"
    ATTACHMENT = "ATTACHMENT"
    CONTACT_ANALYSIS = "CONTACT_ANALYSIS"
    NUMBER = "NUMBER"
    STRING = "STRING"
    DATE = "DATE"
    EMAIL = "EMAIL"
    EMAIL_MESSAGE = "EMAIL_MESSAGE"
    EMAIL_MESSAGE_PLAIN_TEXT = "EMAIL_MESSAGE_PLAIN_TEXT"
    EMAIL_MESSAGE_PLAIN_TEXT_REDACTED = "EMAIL_MESSAGE_PLAIN_TEXT_REDACTED"
    EMAIL_MESSAGE_REDACTED = "EMAIL_MESSAGE_REDACTED"

    __str__ = str.__str__


ReferenceTypeOrStr: TypeAlias = Annotated[ReferenceType | str, open_enum_validator(ReferenceType)]
