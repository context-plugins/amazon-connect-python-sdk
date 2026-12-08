from __future__ import annotations

from dataclasses import dataclass

from ..core import UrlTemplate
from .server_config import ServerConfig


@dataclass(frozen=True, slots=True)
class Server:
    config: ServerConfig

    def default(self, path: str) -> UrlTemplate:
        return self.config.default.resolve(path)

    def default_amazon_connect_service_applications_api(self, path: str) -> UrlTemplate:
        return self.config.default_amazon_connect_service_applications_api.resolve(path)

    def secondary(self, path: str) -> UrlTemplate:
        return self.config.secondary.resolve(path)

    def default_amazon_connect_service_campaigns_api(self, path: str) -> UrlTemplate:
        return self.config.default_amazon_connect_service_campaigns_api.resolve(path)

    def default_amazon_connect_service_case_rules_api(self, path: str) -> UrlTemplate:
        return self.config.default_amazon_connect_service_case_rules_api.resolve(path)

    def tertiary(self, path: str) -> UrlTemplate:
        return self.config.tertiary.resolve(path)

    def tertiary_amazon_connect_service_operations_api(self, path: str) -> UrlTemplate:
        return self.config.tertiary_amazon_connect_service_operations_api.resolve(path)

    def default_amazon_connect_service_participant_api(self, path: str) -> UrlTemplate:
        return self.config.default_amazon_connect_service_participant_api.resolve(path)
