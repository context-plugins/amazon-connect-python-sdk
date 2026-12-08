from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PublishStatusListRules(str, Enum):
    DRAFT = "DRAFT"
    PUBLISHED = "PUBLISHED"

    __str__ = str.__str__


PublishStatusListRulesOrStr: TypeAlias = Annotated[
    PublishStatusListRules | str, open_enum_validator(PublishStatusListRules)
]
