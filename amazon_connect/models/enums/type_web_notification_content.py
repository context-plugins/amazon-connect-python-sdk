from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeWebNotificationContent(str, Enum):
    """The type of web notification to send."""

    WIDGET_VIEW = "WIDGET_VIEW"
    WIDGET_ACTION = "WIDGET_ACTION"

    __str__ = str.__str__


TypeWebNotificationContentOrStr: TypeAlias = Annotated[
    TypeWebNotificationContent | str, open_enum_validator(TypeWebNotificationContent)
]
