from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttachmentScopeUpdateAttachedFilesConfigurationResponse(str, Enum):
    """The scope of the attachment."""

    EMAIL = "EMAIL"
    CHAT = "CHAT"
    CASE = "CASE"
    TASK = "TASK"

    __str__ = str.__str__


AttachmentScopeUpdateAttachedFilesConfigurationResponseOrStr: TypeAlias = Annotated[
    AttachmentScopeUpdateAttachedFilesConfigurationResponse | str,
    open_enum_validator(AttachmentScopeUpdateAttachedFilesConfigurationResponse),
]
