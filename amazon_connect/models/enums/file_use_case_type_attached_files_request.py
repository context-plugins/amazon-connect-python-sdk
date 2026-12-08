from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileUseCaseTypeAttachedFilesRequest(str, Enum):
    """The use case for the file. Only ATTACHMENTS are supported."""

    CONTACT_ANALYSIS = "CONTACT_ANALYSIS"
    EMAIL_MESSAGE = "EMAIL_MESSAGE"
    EMAIL_MESSAGE_PLAIN_TEXT = "EMAIL_MESSAGE_PLAIN_TEXT"
    EMAIL_MESSAGE_REDACTED = "EMAIL_MESSAGE_REDACTED"
    EMAIL_MESSAGE_PLAIN_TEXT_REDACTED = "EMAIL_MESSAGE_PLAIN_TEXT_REDACTED"
    ATTACHMENT = "ATTACHMENT"
    VOICE_RECORDING = "VOICE_RECORDING"

    __str__ = str.__str__


FileUseCaseTypeAttachedFilesRequestOrStr: TypeAlias = Annotated[
    FileUseCaseTypeAttachedFilesRequest | str, open_enum_validator(FileUseCaseTypeAttachedFilesRequest)
]
