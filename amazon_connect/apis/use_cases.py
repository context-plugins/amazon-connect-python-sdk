from __future__ import annotations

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
from ..errors.create_use_case_error import CreateUseCaseErrorBody, create_use_case_error_mapper
from ..errors.delete_use_case_error import DeleteUseCaseErrorBody, delete_use_case_error_mapper
from ..errors.list_use_cases_error import ListUseCasesErrorBody, list_use_cases_error_mapper
from ..models.create_use_case_response import CreateUseCaseResponse
from ..models.instance_integration_associations_use_cases_request import (
    InstanceIntegrationAssociationsUseCasesRequest,
    InstanceIntegrationAssociationsUseCasesRequestDict,
)
from ..models.list_use_cases_response import ListUseCasesResponse
from ..server.server import Server


class UseCases:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UseCasesWithRawResponse(client, server, auth)

    def create_use_case(
        self,
        instance_id: str,
        integration_association_id: str,
        *,
        body: (
            InstanceIntegrationAssociationsUseCasesRequest | InstanceIntegrationAssociationsUseCasesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateUseCaseResponse:
        """Creates a use case for an integration association.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_association_id: The identifier for the integration association.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidRequestException |
                ResourceNotFoundException | DuplicateResourceException | ThrottlingException | InternalServiceException
                | RawError``."""
        return unwrap(
            self._with_raw_response.create_use_case(
                instance_id, integration_association_id, body=body, request_options=request_options
            ),
        )

    def delete_use_case(
        self,
        instance_id: str,
        integration_association_id: str,
        use_case_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a use case from an integration association.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_association_id: The identifier for the integration association.
            use_case_id: The identifier for the use case.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_use_case(
                instance_id, integration_association_id, use_case_id, request_options=request_options
            ),
        )

    def list_use_cases(
        self,
        instance_id: str,
        integration_association_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListUseCasesResponse:
        """Lists the use cases for the integration association.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_association_id: The identifier for the integration association.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_use_cases(
                instance_id,
                integration_association_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> UseCasesWithRawResponse:
        return self._with_raw_response


class AsyncUseCases:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUseCasesWithRawResponse(client, server, auth)

    async def create_use_case(
        self,
        instance_id: str,
        integration_association_id: str,
        *,
        body: (
            InstanceIntegrationAssociationsUseCasesRequest | InstanceIntegrationAssociationsUseCasesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateUseCaseResponse:
        """Creates a use case for an integration association.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_association_id: The identifier for the integration association.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidRequestException |
                ResourceNotFoundException | DuplicateResourceException | ThrottlingException | InternalServiceException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.create_use_case(
                instance_id, integration_association_id, body=body, request_options=request_options
            ),
        )

    async def delete_use_case(
        self,
        instance_id: str,
        integration_association_id: str,
        use_case_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a use case from an integration association.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_association_id: The identifier for the integration association.
            use_case_id: The identifier for the use case.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_use_case(
                instance_id, integration_association_id, use_case_id, request_options=request_options
            ),
        )

    async def list_use_cases(
        self,
        instance_id: str,
        integration_association_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListUseCasesResponse:
        """Lists the use cases for the integration association.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_association_id: The identifier for the integration association.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_use_cases(
                instance_id,
                integration_association_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncUseCasesWithRawResponse:
        return self._with_raw_response


class UseCasesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_use_case(
        self,
        instance_id: str,
        integration_association_id: str,
        *,
        body: (
            InstanceIntegrationAssociationsUseCasesRequest | InstanceIntegrationAssociationsUseCasesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateUseCaseResponse, CreateUseCaseErrorBody]:
        """Creates a use case for an integration association.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_association_id: The identifier for the integration association.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/instance/{InstanceId}/integration-associations/{IntegrationAssociationId}/use-cases"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("IntegrationAssociationId", integration_association_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    InstanceIntegrationAssociationsUseCasesRequest
                    | InstanceIntegrationAssociationsUseCasesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateUseCaseResponse],
            error_mapper=create_use_case_error_mapper,
            request_options=request_options,
        )

    def delete_use_case(
        self,
        instance_id: str,
        integration_association_id: str,
        use_case_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteUseCaseErrorBody]:
        """Deletes a use case from an integration association.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_association_id: The identifier for the integration association.
            use_case_id: The identifier for the use case.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/instance/{InstanceId}/integration-associations/{IntegrationAssociationId}/use-cases/{UseCaseId}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("IntegrationAssociationId", integration_association_id),
                param[str]("UseCaseId", use_case_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_use_case_error_mapper,
            request_options=request_options,
        )

    def list_use_cases(
        self,
        instance_id: str,
        integration_association_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListUseCasesResponse, ListUseCasesErrorBody]:
        """Lists the use cases for the integration association.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_association_id: The identifier for the integration association.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/instance/{InstanceId}/integration-associations/{IntegrationAssociationId}/use-cases"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("IntegrationAssociationId", integration_association_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListUseCasesResponse],
            error_mapper=list_use_cases_error_mapper,
            request_options=request_options,
        )


class AsyncUseCasesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_use_case(
        self,
        instance_id: str,
        integration_association_id: str,
        *,
        body: (
            InstanceIntegrationAssociationsUseCasesRequest | InstanceIntegrationAssociationsUseCasesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateUseCaseResponse, CreateUseCaseErrorBody]:
        """Creates a use case for an integration association.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_association_id: The identifier for the integration association.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/instance/{InstanceId}/integration-associations/{IntegrationAssociationId}/use-cases"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("IntegrationAssociationId", integration_association_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    InstanceIntegrationAssociationsUseCasesRequest
                    | InstanceIntegrationAssociationsUseCasesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateUseCaseResponse],
            error_mapper=create_use_case_error_mapper,
            request_options=request_options,
        )

    async def delete_use_case(
        self,
        instance_id: str,
        integration_association_id: str,
        use_case_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteUseCaseErrorBody]:
        """Deletes a use case from an integration association.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_association_id: The identifier for the integration association.
            use_case_id: The identifier for the use case.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/instance/{InstanceId}/integration-associations/{IntegrationAssociationId}/use-cases/{UseCaseId}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("IntegrationAssociationId", integration_association_id),
                param[str]("UseCaseId", use_case_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_use_case_error_mapper,
            request_options=request_options,
        )

    async def list_use_cases(
        self,
        instance_id: str,
        integration_association_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListUseCasesResponse, ListUseCasesErrorBody]:
        """Lists the use cases for the integration association.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_association_id: The identifier for the integration association.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/instance/{InstanceId}/integration-associations/{IntegrationAssociationId}/use-cases"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("IntegrationAssociationId", integration_association_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListUseCasesResponse],
            error_mapper=list_use_cases_error_mapper,
            request_options=request_options,
        )
