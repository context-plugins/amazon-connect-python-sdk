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
from ..errors.create_case_error import CreateCaseErrorBody, create_case_error_mapper
from ..errors.delete_case_error import DeleteCaseErrorBody, delete_case_error_mapper
from ..errors.get_case_error import GetCaseErrorBody, get_case_error_mapper
from ..errors.update_case_error import UpdateCaseErrorBody, update_case_error_mapper
from ..models.create_case_response import CreateCaseResponse
from ..models.domains_cases_request import DomainsCasesRequest, DomainsCasesRequestDict
from ..models.domains_cases_request_get_case import DomainsCasesRequestGetCase, DomainsCasesRequestGetCaseDict
from ..models.domains_cases_request_update_case import DomainsCasesRequestUpdateCase, DomainsCasesRequestUpdateCaseDict
from ..models.get_case_response import GetCaseResponse
from ..server.server import Server


class Cases:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CasesWithRawResponse(client, server, auth)

    def create_case(
        self,
        domain_id: str,
        *,
        body: DomainsCasesRequest | DomainsCasesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCaseResponse:
        """If you provide a value for PerformedBy.UserArn, you must also have the connect:DescribeUser permission on the
        user ARN that you provide. Creates a case in the specified Cases domain. Case system and custom fields are taken
        as an array id/value pairs with a declared data types. When creating a case from a template that has tag
        propagation configurations, the specified tags are automatically applied to the case. The following field is
        always required when creating a case: title The following field may be required depending on the template
        configuration: customer_id - Required only if the template's requiredFields list includes customer_id. When
        required, provide the full customer profile ARN in this format:
        arn:aws:profile:your_AWS_Region:your_AWS_account_ID:domains/your_profiles_domain_name/profiles/profile_ID. When
        not required, the field is optional and can be omitted, added, changed, or removed after case creation.

        Args:
            domain_id: The unique identifier of the Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException
                | CasesResourceNotFoundException | CasesConflictException | CasesThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_case(domain_id, body=body, request_options=request_options))

    def delete_case(
        self, domain_id: str, case_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """The DeleteCase API permanently deletes a case and all its associated resources from the cases data store.
        After a successful deletion, you cannot: Retrieve related items Access audit history Perform any operations that
        require the CaseID You can't delete a case while it's part of a merge that is running, as either the primary or
        the secondary case. The request fails with a ConflictException. For more information, see StartMergeCases. This
        action is irreversible. After you delete a case, you cannot recover its data.

        Args:
            domain_id: A unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException
                | CasesResourceNotFoundException | CasesConflictException | CasesThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_case(domain_id, case_id, request_options=request_options))

    def get_case(
        self,
        case_id: str,
        domain_id: str,
        *,
        body: DomainsCasesRequestGetCase | DomainsCasesRequestGetCaseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCaseResponse:
        """Returns information about a specific case if it exists.

        Args:
            case_id: A unique identifier of the case.
            domain_id: The unique identifier of the Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException |
                CasesResourceNotFoundException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_case(case_id, domain_id, body=body, request_options=request_options))

    def update_case(
        self,
        domain_id: str,
        case_id: str,
        *,
        body: DomainsCasesRequestUpdateCase | DomainsCasesRequestUpdateCaseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """If you provide a value for PerformedBy.UserArn, you must also have the connect:DescribeUser permission on the
        user ARN that you provide. Updates the values of fields on a case. Fields to be updated are received as an array
        of id/value pairs identical to the CreateCase input. If the case is the secondary case of a merge that is
        running, the request fails with a ConflictException. For more information, see StartMergeCases. If the action is
        successful, the service sends back an HTTP 200 response with an empty HTTP body.

        Args:
            domain_id: The unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException
                | CasesResourceNotFoundException | CasesConflictException | CasesThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_case(domain_id, case_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CasesWithRawResponse:
        return self._with_raw_response


class AsyncCases:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCasesWithRawResponse(client, server, auth)

    async def create_case(
        self,
        domain_id: str,
        *,
        body: DomainsCasesRequest | DomainsCasesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCaseResponse:
        """If you provide a value for PerformedBy.UserArn, you must also have the connect:DescribeUser permission on the
        user ARN that you provide. Creates a case in the specified Cases domain. Case system and custom fields are taken
        as an array id/value pairs with a declared data types. When creating a case from a template that has tag
        propagation configurations, the specified tags are automatically applied to the case. The following field is
        always required when creating a case: title The following field may be required depending on the template
        configuration: customer_id - Required only if the template's requiredFields list includes customer_id. When
        required, provide the full customer profile ARN in this format:
        arn:aws:profile:your_AWS_Region:your_AWS_account_ID:domains/your_profiles_domain_name/profiles/profile_ID. When
        not required, the field is optional and can be omitted, added, changed, or removed after case creation.

        Args:
            domain_id: The unique identifier of the Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException
                | CasesResourceNotFoundException | CasesConflictException | CasesThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_case(domain_id, body=body, request_options=request_options))

    async def delete_case(
        self, domain_id: str, case_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """The DeleteCase API permanently deletes a case and all its associated resources from the cases data store.
        After a successful deletion, you cannot: Retrieve related items Access audit history Perform any operations that
        require the CaseID You can't delete a case while it's part of a merge that is running, as either the primary or
        the secondary case. The request fails with a ConflictException. For more information, see StartMergeCases. This
        action is irreversible. After you delete a case, you cannot recover its data.

        Args:
            domain_id: A unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException
                | CasesResourceNotFoundException | CasesConflictException | CasesThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_case(domain_id, case_id, request_options=request_options))

    async def get_case(
        self,
        case_id: str,
        domain_id: str,
        *,
        body: DomainsCasesRequestGetCase | DomainsCasesRequestGetCaseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCaseResponse:
        """Returns information about a specific case if it exists.

        Args:
            case_id: A unique identifier of the case.
            domain_id: The unique identifier of the Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException |
                CasesResourceNotFoundException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_case(case_id, domain_id, body=body, request_options=request_options)
        )

    async def update_case(
        self,
        domain_id: str,
        case_id: str,
        *,
        body: DomainsCasesRequestUpdateCase | DomainsCasesRequestUpdateCaseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """If you provide a value for PerformedBy.UserArn, you must also have the connect:DescribeUser permission on the
        user ARN that you provide. Updates the values of fields on a case. Fields to be updated are received as an array
        of id/value pairs identical to the CreateCase input. If the case is the secondary case of a merge that is
        running, the request fails with a ConflictException. For more information, see StartMergeCases. If the action is
        successful, the service sends back an HTTP 200 response with an empty HTTP body.

        Args:
            domain_id: The unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException
                | CasesResourceNotFoundException | CasesConflictException | CasesThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_case(domain_id, case_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCasesWithRawResponse:
        return self._with_raw_response


class CasesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_case(
        self,
        domain_id: str,
        *,
        body: DomainsCasesRequest | DomainsCasesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCaseResponse, CreateCaseErrorBody]:
        """If you provide a value for PerformedBy.UserArn, you must also have the connect:DescribeUser permission on the
        user ARN that you provide. Creates a case in the specified Cases domain. Case system and custom fields are taken
        as an array id/value pairs with a declared data types. When creating a case from a template that has tag
        propagation configurations, the specified tags are automatically applied to the case. The following field is
        always required when creating a case: title The following field may be required depending on the template
        configuration: customer_id - Required only if the template's requiredFields list includes customer_id. When
        required, provide the full customer profile ARN in this format:
        arn:aws:profile:your_AWS_Region:your_AWS_account_ID:domains/your_profiles_domain_name/profiles/profile_ID. When
        not required, the field is optional and can be omitted, added, changed, or removed after case creation.

        Args:
            domain_id: The unique identifier of the Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/domains/{domainId}/cases"),
            path_params=[param[str]("domainId", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsCasesRequest | DomainsCasesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCaseResponse],
            error_mapper=create_case_error_mapper,
            request_options=request_options,
        )

    def delete_case(
        self, domain_id: str, case_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCaseErrorBody]:
        """The DeleteCase API permanently deletes a case and all its associated resources from the cases data store.
        After a successful deletion, you cannot: Retrieve related items Access audit history Perform any operations that
        require the CaseID You can't delete a case while it's part of a merge that is running, as either the primary or
        the secondary case. The request fails with a ConflictException. For more information, see StartMergeCases. This
        action is irreversible. After you delete a case, you cannot recover its data.

        Args:
            domain_id: A unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/cases/{caseId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("caseId", case_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_case_error_mapper,
            request_options=request_options,
        )

    def get_case(
        self,
        case_id: str,
        domain_id: str,
        *,
        body: DomainsCasesRequestGetCase | DomainsCasesRequestGetCaseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCaseResponse, GetCaseErrorBody]:
        """Returns information about a specific case if it exists.

        Args:
            case_id: A unique identifier of the case.
            domain_id: The unique identifier of the Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/cases/{caseId}"
            ),
            path_params=[param[str]("caseId", case_id), param[str]("domainId", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsCasesRequestGetCase | DomainsCasesRequestGetCaseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCaseResponse],
            error_mapper=get_case_error_mapper,
            request_options=request_options,
        )

    def update_case(
        self,
        domain_id: str,
        case_id: str,
        *,
        body: DomainsCasesRequestUpdateCase | DomainsCasesRequestUpdateCaseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateCaseErrorBody]:
        """If you provide a value for PerformedBy.UserArn, you must also have the connect:DescribeUser permission on the
        user ARN that you provide. Updates the values of fields on a case. Fields to be updated are received as an array
        of id/value pairs identical to the CreateCase input. If the case is the secondary case of a merge that is
        running, the request fails with a ConflictException. For more information, see StartMergeCases. If the action is
        successful, the service sends back an HTTP 200 response with an empty HTTP body.

        Args:
            domain_id: The unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/cases/{caseId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("caseId", case_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsCasesRequestUpdateCase | DomainsCasesRequestUpdateCaseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_case_error_mapper,
            request_options=request_options,
        )


class AsyncCasesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_case(
        self,
        domain_id: str,
        *,
        body: DomainsCasesRequest | DomainsCasesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCaseResponse, CreateCaseErrorBody]:
        """If you provide a value for PerformedBy.UserArn, you must also have the connect:DescribeUser permission on the
        user ARN that you provide. Creates a case in the specified Cases domain. Case system and custom fields are taken
        as an array id/value pairs with a declared data types. When creating a case from a template that has tag
        propagation configurations, the specified tags are automatically applied to the case. The following field is
        always required when creating a case: title The following field may be required depending on the template
        configuration: customer_id - Required only if the template's requiredFields list includes customer_id. When
        required, provide the full customer profile ARN in this format:
        arn:aws:profile:your_AWS_Region:your_AWS_account_ID:domains/your_profiles_domain_name/profiles/profile_ID. When
        not required, the field is optional and can be omitted, added, changed, or removed after case creation.

        Args:
            domain_id: The unique identifier of the Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/domains/{domainId}/cases"),
            path_params=[param[str]("domainId", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsCasesRequest | DomainsCasesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCaseResponse],
            error_mapper=create_case_error_mapper,
            request_options=request_options,
        )

    async def delete_case(
        self, domain_id: str, case_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCaseErrorBody]:
        """The DeleteCase API permanently deletes a case and all its associated resources from the cases data store.
        After a successful deletion, you cannot: Retrieve related items Access audit history Perform any operations that
        require the CaseID You can't delete a case while it's part of a merge that is running, as either the primary or
        the secondary case. The request fails with a ConflictException. For more information, see StartMergeCases. This
        action is irreversible. After you delete a case, you cannot recover its data.

        Args:
            domain_id: A unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/cases/{caseId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("caseId", case_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_case_error_mapper,
            request_options=request_options,
        )

    async def get_case(
        self,
        case_id: str,
        domain_id: str,
        *,
        body: DomainsCasesRequestGetCase | DomainsCasesRequestGetCaseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCaseResponse, GetCaseErrorBody]:
        """Returns information about a specific case if it exists.

        Args:
            case_id: A unique identifier of the case.
            domain_id: The unique identifier of the Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/cases/{caseId}"
            ),
            path_params=[param[str]("caseId", case_id), param[str]("domainId", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsCasesRequestGetCase | DomainsCasesRequestGetCaseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCaseResponse],
            error_mapper=get_case_error_mapper,
            request_options=request_options,
        )

    async def update_case(
        self,
        domain_id: str,
        case_id: str,
        *,
        body: DomainsCasesRequestUpdateCase | DomainsCasesRequestUpdateCaseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateCaseErrorBody]:
        """If you provide a value for PerformedBy.UserArn, you must also have the connect:DescribeUser permission on the
        user ARN that you provide. Updates the values of fields on a case. Fields to be updated are received as an array
        of id/value pairs identical to the CreateCase input. If the case is the secondary case of a merge that is
        running, the request fails with a ConflictException. For more information, see StartMergeCases. If the action is
        successful, the service sends back an HTTP 200 response with an empty HTTP body.

        Args:
            domain_id: The unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/cases/{caseId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("caseId", case_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsCasesRequestUpdateCase | DomainsCasesRequestUpdateCaseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_case_error_mapper,
            request_options=request_options,
        )
