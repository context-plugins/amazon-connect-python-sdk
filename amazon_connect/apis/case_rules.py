from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_case_rule_error import CreateCaseRuleErrorBody, create_case_rule_error_mapper
from ..errors.delete_case_rule_error import DeleteCaseRuleErrorBody, delete_case_rule_error_mapper
from ..errors.update_case_rule_error import UpdateCaseRuleErrorBody, update_case_rule_error_mapper
from ..models.create_case_rule_response import CreateCaseRuleResponse
from ..models.domains_case_rules_request import DomainsCaseRulesRequest, DomainsCaseRulesRequestDict
from ..models.domains_case_rules_request_update_case_rule import (
    DomainsCaseRulesRequestUpdateCaseRule,
    DomainsCaseRulesRequestUpdateCaseRuleDict,
)
from ..server.server import Server


class CaseRules:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CaseRulesWithRawResponse(client, server, auth)

    def create_case_rule(
        self,
        domain_id: str,
        *,
        body: DomainsCaseRulesRequest | DomainsCaseRulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCaseRuleResponse:
        """Creates a new case rule. In the Connect Customer admin website, case rules are known as case field
        conditions. For more information about case field conditions, see Add case field conditions to a case template.

        Args:
            domain_id: Unique identifier of a Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | CasesServiceQuotaExceededException | CasesAccessDeniedException | CasesResourceNotFoundException |
                CasesConflictException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_case_rule(domain_id, body=body, request_options=request_options))

    def delete_case_rule(
        self, domain_id: str, case_rule_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a case rule. In the Connect Customer admin website, case rules are known as case field conditions.
        For more information about case field conditions, see Add case field conditions to a case template.

        Args:
            domain_id: Unique identifier of a Cases domain.
            case_rule_id: Unique identifier of a case rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``CasesAccessDeniedException | CasesResourceNotFoundException |
                CasesConflictException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_case_rule(domain_id, case_rule_id, request_options=request_options)
        )

    def update_case_rule(
        self,
        domain_id: str,
        case_rule_id: str,
        *,
        body: DomainsCaseRulesRequestUpdateCaseRule | DomainsCaseRulesRequestUpdateCaseRuleDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a case rule. In the Connect Customer admin website, case rules are known as case field conditions.
        For more information about case field conditions, see Add case field conditions to a case template.

        Args:
            domain_id: Unique identifier of a Cases domain.
            case_rule_id: Unique identifier of a case rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | CasesServiceQuotaExceededException | CasesAccessDeniedException | CasesResourceNotFoundException |
                CasesConflictException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_case_rule(
                domain_id, case_rule_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CaseRulesWithRawResponse:
        return self._with_raw_response


class AsyncCaseRules:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCaseRulesWithRawResponse(client, server, auth)

    async def create_case_rule(
        self,
        domain_id: str,
        *,
        body: DomainsCaseRulesRequest | DomainsCaseRulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCaseRuleResponse:
        """Creates a new case rule. In the Connect Customer admin website, case rules are known as case field
        conditions. For more information about case field conditions, see Add case field conditions to a case template.

        Args:
            domain_id: Unique identifier of a Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | CasesServiceQuotaExceededException | CasesAccessDeniedException | CasesResourceNotFoundException |
                CasesConflictException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_case_rule(domain_id, body=body, request_options=request_options)
        )

    async def delete_case_rule(
        self, domain_id: str, case_rule_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a case rule. In the Connect Customer admin website, case rules are known as case field conditions.
        For more information about case field conditions, see Add case field conditions to a case template.

        Args:
            domain_id: Unique identifier of a Cases domain.
            case_rule_id: Unique identifier of a case rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``CasesAccessDeniedException | CasesResourceNotFoundException |
                CasesConflictException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_case_rule(domain_id, case_rule_id, request_options=request_options)
        )

    async def update_case_rule(
        self,
        domain_id: str,
        case_rule_id: str,
        *,
        body: DomainsCaseRulesRequestUpdateCaseRule | DomainsCaseRulesRequestUpdateCaseRuleDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a case rule. In the Connect Customer admin website, case rules are known as case field conditions.
        For more information about case field conditions, see Add case field conditions to a case template.

        Args:
            domain_id: Unique identifier of a Cases domain.
            case_rule_id: Unique identifier of a case rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | CasesServiceQuotaExceededException | CasesAccessDeniedException | CasesResourceNotFoundException |
                CasesConflictException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_case_rule(
                domain_id, case_rule_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCaseRulesWithRawResponse:
        return self._with_raw_response


class CaseRulesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_case_rule(
        self,
        domain_id: str,
        *,
        body: DomainsCaseRulesRequest | DomainsCaseRulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCaseRuleResponse, CreateCaseRuleErrorBody]:
        """Creates a new case rule. In the Connect Customer admin website, case rules are known as case field
        conditions. For more information about case field conditions, see Add case field conditions to a case template.

        Args:
            domain_id: Unique identifier of a Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/domains/{domainId}/case-rules"),
            path_params=[param[str]("domainId", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsCaseRulesRequest | DomainsCaseRulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCaseRuleResponse],
            error_mapper=create_case_rule_error_mapper,
            request_options=request_options,
        )

    def delete_case_rule(
        self, domain_id: str, case_rule_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCaseRuleErrorBody]:
        """Deletes a case rule. In the Connect Customer admin website, case rules are known as case field conditions.
        For more information about case field conditions, see Add case field conditions to a case template.

        Args:
            domain_id: Unique identifier of a Cases domain.
            case_rule_id: Unique identifier of a case rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/case-rules/{caseRuleId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("caseRuleId", case_rule_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_case_rule_error_mapper,
            request_options=request_options,
        )

    def update_case_rule(
        self,
        domain_id: str,
        case_rule_id: str,
        *,
        body: DomainsCaseRulesRequestUpdateCaseRule | DomainsCaseRulesRequestUpdateCaseRuleDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateCaseRuleErrorBody]:
        """Updates a case rule. In the Connect Customer admin website, case rules are known as case field conditions.
        For more information about case field conditions, see Add case field conditions to a case template.

        Args:
            domain_id: Unique identifier of a Cases domain.
            case_rule_id: Unique identifier of a case rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/case-rules/{caseRuleId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("caseRuleId", case_rule_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsCaseRulesRequestUpdateCaseRule | DomainsCaseRulesRequestUpdateCaseRuleDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_case_rule_error_mapper,
            request_options=request_options,
        )


class AsyncCaseRulesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_case_rule(
        self,
        domain_id: str,
        *,
        body: DomainsCaseRulesRequest | DomainsCaseRulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCaseRuleResponse, CreateCaseRuleErrorBody]:
        """Creates a new case rule. In the Connect Customer admin website, case rules are known as case field
        conditions. For more information about case field conditions, see Add case field conditions to a case template.

        Args:
            domain_id: Unique identifier of a Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/domains/{domainId}/case-rules"),
            path_params=[param[str]("domainId", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsCaseRulesRequest | DomainsCaseRulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCaseRuleResponse],
            error_mapper=create_case_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_case_rule(
        self, domain_id: str, case_rule_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCaseRuleErrorBody]:
        """Deletes a case rule. In the Connect Customer admin website, case rules are known as case field conditions.
        For more information about case field conditions, see Add case field conditions to a case template.

        Args:
            domain_id: Unique identifier of a Cases domain.
            case_rule_id: Unique identifier of a case rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/case-rules/{caseRuleId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("caseRuleId", case_rule_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_case_rule_error_mapper,
            request_options=request_options,
        )

    async def update_case_rule(
        self,
        domain_id: str,
        case_rule_id: str,
        *,
        body: DomainsCaseRulesRequestUpdateCaseRule | DomainsCaseRulesRequestUpdateCaseRuleDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateCaseRuleErrorBody]:
        """Updates a case rule. In the Connect Customer admin website, case rules are known as case field conditions.
        For more information about case field conditions, see Add case field conditions to a case template.

        Args:
            domain_id: Unique identifier of a Cases domain.
            case_rule_id: Unique identifier of a case rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/case-rules/{caseRuleId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("caseRuleId", case_rule_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsCaseRulesRequestUpdateCaseRule | DomainsCaseRulesRequestUpdateCaseRuleDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_case_rule_error_mapper,
            request_options=request_options,
        )
