from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEvaluationFormAiVersionLifecycle(str, Enum):
    """The status of the AI version. Valid values: Latest - The most recent AI version. Preview - An AI version
    available for preview. Active - An AI version that is currently available. Deprecated - An AI version that is no
    longer recommended for use. Removed - An AI version that is no longer available."""

    LATEST = "LATEST"
    PREVIEW = "PREVIEW"
    ACTIVE = "ACTIVE"
    DEPRECATED = "DEPRECATED"

    __str__ = str.__str__


StatusEvaluationFormAiVersionLifecycleOrStr: TypeAlias = Annotated[
    StatusEvaluationFormAiVersionLifecycle | str, open_enum_validator(StatusEvaluationFormAiVersionLifecycle)
]
