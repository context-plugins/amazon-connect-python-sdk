from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusView(str, Enum):
    """Indicates the view status as either SAVED or PUBLISHED. The PUBLISHED status will initiate validation on the
    content."""

    PUBLISHED = "PUBLISHED"
    SAVED = "SAVED"

    __str__ = str.__str__


StatusViewOrStr: TypeAlias = Annotated[StatusView | str, open_enum_validator(StatusView)]
