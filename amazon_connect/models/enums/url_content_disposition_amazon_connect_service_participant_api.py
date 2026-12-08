from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UrlContentDispositionAmazonConnectServiceParticipantApi(str, Enum):
    """Specifies how a browser handles the file at the pre-signed URL. The following values are valid: INLINE Displays
    the file in the browser. ATTACHMENT Downloads the file. This is the default behavior."""

    INLINE = "INLINE"
    ATTACHMENT = "ATTACHMENT"

    __str__ = str.__str__


UrlContentDispositionAmazonConnectServiceParticipantApiOrStr: TypeAlias = Annotated[
    UrlContentDispositionAmazonConnectServiceParticipantApi | str,
    open_enum_validator(UrlContentDispositionAmazonConnectServiceParticipantApi),
]
