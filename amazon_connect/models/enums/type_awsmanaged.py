from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsmanaged(str, Enum):
    """The type of the security profile: AWS_MANAGED or CUSTOMER_MANAGED."""

    AWS_MANAGED = "AWS_MANAGED"
    CUSTOMER_MANAGED = "CUSTOMER_MANAGED"

    __str__ = str.__str__


TypeAwsmanagedOrStr: TypeAlias = Annotated[TypeAwsmanaged | str, open_enum_validator(TypeAwsmanaged)]
