from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BehaviorRulesConfiguration(str, Enum):
    """Controls whether Contact Lens rules are evaluated for the contact. Valid values: Enable | Disable."""

    ENABLE = "Enable"
    DISABLE = "Disable"

    __str__ = str.__str__


BehaviorRulesConfigurationOrStr: TypeAlias = Annotated[
    BehaviorRulesConfiguration | str, open_enum_validator(BehaviorRulesConfiguration)
]
