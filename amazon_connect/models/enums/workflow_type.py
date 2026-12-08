from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WorkflowType(str, Enum):
    """The type of workflow. The only supported value is APPFLOW_INTEGRATION."""

    APPFLOW_INTEGRATION = "APPFLOW_INTEGRATION"

    __str__ = str.__str__


WorkflowTypeOrStr: TypeAlias = Annotated[WorkflowType | str, open_enum_validator(WorkflowType)]
