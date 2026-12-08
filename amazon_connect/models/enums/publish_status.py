from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PublishStatus(str, Enum):
    """The publish status of the rule."""

    DRAFT = "DRAFT"
    PUBLISHED = "PUBLISHED"

    __str__ = str.__str__


PublishStatusOrStr: TypeAlias = Annotated[PublishStatus | str, open_enum_validator(PublishStatus)]
