from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypePreEvaluationFilter(str, Enum):
    """The type of resource to filter on. Valid values: CONTACT - Filter on attributes of the contact, such as tags
    assigned to the contact. CONTACT_EVALUATION - Filter on attributes of the contact evaluation, such as tags assigned
    to the contact evaluation, for rules triggered on the OnContactEvaluationSubmit event source."""

    CONTACT = "CONTACT"
    CONTACT_EVALUATION = "CONTACT_EVALUATION"

    __str__ = str.__str__


ResourceTypePreEvaluationFilterOrStr: TypeAlias = Annotated[
    ResourceTypePreEvaluationFilter | str, open_enum_validator(ResourceTypePreEvaluationFilter)
]
