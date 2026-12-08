from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .section import Section, SectionDict


class LayoutSections(SdkBaseModel):
    sections: Optional[list[Section]] = UNSET


class LayoutSectionsDict(TypedDict):
    sections: NotRequired[list[SectionDict]]
