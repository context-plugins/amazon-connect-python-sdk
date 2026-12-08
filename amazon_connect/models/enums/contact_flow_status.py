from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContactFlowStatus(str, Enum):
    """The status of the flow."""

    PUBLISHED = "PUBLISHED"
    SAVED = "SAVED"

    __str__ = str.__str__


ContactFlowStatusOrStr: TypeAlias = Annotated[ContactFlowStatus | str, open_enum_validator(ContactFlowStatus)]
