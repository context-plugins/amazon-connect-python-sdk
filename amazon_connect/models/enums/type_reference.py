from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeReference(str, Enum):
    """The type of the reference. DATE must be of type Epoch timestamp."""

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


TypeReferenceOrStr: TypeAlias = Annotated[TypeReference | str, open_enum_validator(TypeReference)]
