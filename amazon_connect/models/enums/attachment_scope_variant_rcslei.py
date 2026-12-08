from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttachmentScopeVariantRcslei(str, Enum):
    EMAIL = "EMAIL"
    CHAT = "CHAT"
    CASE = "CASE"
    TASK = "TASK"

    __str__ = str.__str__


AttachmentScopeVariantRcsleiOrStr: TypeAlias = Annotated[
    AttachmentScopeVariantRcslei | str, open_enum_validator(AttachmentScopeVariantRcslei)
]
