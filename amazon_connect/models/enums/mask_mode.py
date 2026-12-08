from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MaskMode(str, Enum):
    """The masking mode that determines how redacted content is replaced in the output. Valid values: PII (replaces with
    the literal string [PII]) | EntityType (replaces with the entity type name, for example [NAME])."""

    PII = "PII"
    ENTITY_TYPE = "EntityType"

    __str__ = str.__str__


MaskModeOrStr: TypeAlias = Annotated[MaskMode | str, open_enum_validator(MaskMode)]
