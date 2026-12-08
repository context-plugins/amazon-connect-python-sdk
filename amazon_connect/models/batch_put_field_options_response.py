from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_option_error import FieldOptionError, FieldOptionErrorDict


class BatchPutFieldOptionsResponse(SdkBaseModel):
    errors: Optional[list[FieldOptionError]] = UNSET
    """A list of field errors."""


class BatchPutFieldOptionsResponseDict(TypedDict):
    errors: NotRequired[list[FieldOptionErrorDict]]
