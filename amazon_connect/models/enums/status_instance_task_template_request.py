from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInstanceTaskTemplateRequest(str, Enum):
    """Marks a template as ACTIVE or INACTIVE for a task to refer to it. Tasks can only be created from ACTIVE
    templates. If a template is marked as INACTIVE, then a task that refers to this template cannot be created. Although
    this parameter is marked as optional, the service requires it when calling UpdateTaskTemplate."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusInstanceTaskTemplateRequestOrStr: TypeAlias = Annotated[
    StatusInstanceTaskTemplateRequest | str, open_enum_validator(StatusInstanceTaskTemplateRequest)
]
