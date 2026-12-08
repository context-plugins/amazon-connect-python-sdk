from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .images_logo import ImagesLogo, ImagesLogoDict


class WorkspaceThemeImages(SdkBaseModel):
    logo: Optional[ImagesLogo] = Field(default=UNSET, alias="Logo")


class WorkspaceThemeImagesDict(TypedDict):
    logo: NotRequired[ImagesLogoDict]
