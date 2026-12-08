from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MediaTypeWorkspacesMediaRequest(str, Enum):
    """The type of media. Valid values are: IMAGE_LOGO_FAVICON and IMAGE_LOGO_HORIZONTAL."""

    IMAGE_LOGO_LIGHT_FAVICON = "IMAGE_LOGO_LIGHT_FAVICON"
    IMAGE_LOGO_DARK_FAVICON = "IMAGE_LOGO_DARK_FAVICON"
    IMAGE_LOGO_LIGHT_HORIZONTAL = "IMAGE_LOGO_LIGHT_HORIZONTAL"
    IMAGE_LOGO_DARK_HORIZONTAL = "IMAGE_LOGO_DARK_HORIZONTAL"

    __str__ = str.__str__


MediaTypeWorkspacesMediaRequestOrStr: TypeAlias = Annotated[
    MediaTypeWorkspacesMediaRequest | str, open_enum_validator(MediaTypeWorkspacesMediaRequest)
]
