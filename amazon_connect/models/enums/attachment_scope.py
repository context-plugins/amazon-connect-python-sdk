from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttachmentScope(str, Enum):
    """The scope of the attachment. Valid values are EMAIL, CHAT, CASE, and TASK."""

    EMAIL = "EMAIL"
    CHAT = "CHAT"
    CASE = "CASE"
    TASK = "TASK"

    __str__ = str.__str__


AttachmentScopeOrStr: TypeAlias = Annotated[AttachmentScope | str, open_enum_validator(AttachmentScope)]
