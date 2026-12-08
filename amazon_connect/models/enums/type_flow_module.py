from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFlowModule(str, Enum):
    """Only Type we support is MCP."""

    MCP = "MCP"

    __str__ = str.__str__


TypeFlowModuleOrStr: TypeAlias = Annotated[TypeFlowModule | str, open_enum_validator(TypeFlowModule)]
