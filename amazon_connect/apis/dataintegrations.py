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
from ..errors.create_data_integration_error import CreateDataIntegrationErrorBody, create_data_integration_error_mapper
from ..errors.delete_data_integration_error import DeleteDataIntegrationErrorBody, delete_data_integration_error_mapper
from ..errors.get_data_integration_error import GetDataIntegrationErrorBody, get_data_integration_error_mapper
from ..errors.list_data_integrations_error import ListDataIntegrationsErrorBody, list_data_integrations_error_mapper
from ..errors.update_data_integration_error import UpdateDataIntegrationErrorBody, update_data_integration_error_mapper
from ..models.create_data_integration_response import CreateDataIntegrationResponse
from ..models.data_integrations_request import DataIntegrationsRequest, DataIntegrationsRequestDict
from ..models.data_integrations_request_update_data_integration import (
    DataIntegrationsRequestUpdateDataIntegration,
    DataIntegrationsRequestUpdateDataIntegrationDict,
)
from ..models.get_data_integration_response import GetDataIntegrationResponse
from ..models.list_data_integrations_response import ListDataIntegrationsResponse
from ..server.server import Server


class Dataintegrations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataintegrationsWithRawResponse(client, server, auth)

    def create_data_integration(
        self,
        *,
        body: DataIntegrationsRequest | DataIntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDataIntegrationResponse:
        """Creates and persists a DataIntegration resource. You cannot create a DataIntegration association for a
        DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the
        DataIntegration using the CreateDataIntegration API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceError InvalidRequestException
                ResourceQuotaExceededException; ThrottlingException ``error`` is
                ``AppIntegrationsInvalidRequestException | AccessDeniedException | DuplicateResourceException |
                ResourceQuotaExceededException | InternalServiceError | RawError``."""
        return unwrap(self._with_raw_response.create_data_integration(body=body, request_options=request_options))

    def delete_data_integration(
        self, data_integration_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the DataIntegration. Only DataIntegrations that don't have any DataIntegrationAssociations can be
        deleted. Deleting a DataIntegration also deletes the underlying Amazon AppFlow flow and service linked role. You
        cannot create a DataIntegration association for a DataIntegration that has been previously associated. Use a
        different DataIntegration, or recreate the DataIntegration using the CreateDataIntegration API.

        Args:
            data_integration_identifier: A unique identifier for the DataIntegration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(
            self._with_raw_response.delete_data_integration(
                data_integration_identifier, request_options=request_options
            ),
        )

    def get_data_integration(
        self, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDataIntegrationResponse:
        """Returns information about the DataIntegration. You cannot create a DataIntegration association for a
        DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the
        DataIntegration using the CreateDataIntegration API.

        Args:
            identifier: A unique identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(self._with_raw_response.get_data_integration(identifier, request_options=request_options))

    def list_data_integrations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataIntegrationsResponse:
        """Returns a paginated list of DataIntegrations in the account. You cannot create a DataIntegration association
        for a DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the
        DataIntegration using the CreateDataIntegration API.

        Args:
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ThrottlingException ``error``
                is ``AppIntegrationsInvalidRequestException | AccessDeniedException | ThrottlingException |
                InternalServiceError | RawError``."""
        return unwrap(
            self._with_raw_response.list_data_integrations(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_data_integration(
        self,
        identifier: str,
        *,
        body: (
            DataIntegrationsRequestUpdateDataIntegration | DataIntegrationsRequestUpdateDataIntegrationDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the description of a DataIntegration. You cannot create a DataIntegration association for a
        DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the
        DataIntegration using the CreateDataIntegration API.

        Args:
            identifier: A unique identifier for the DataIntegration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(
            self._with_raw_response.update_data_integration(identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> DataintegrationsWithRawResponse:
        return self._with_raw_response


class AsyncDataintegrations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataintegrationsWithRawResponse(client, server, auth)

    async def create_data_integration(
        self,
        *,
        body: DataIntegrationsRequest | DataIntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDataIntegrationResponse:
        """Creates and persists a DataIntegration resource. You cannot create a DataIntegration association for a
        DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the
        DataIntegration using the CreateDataIntegration API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceError InvalidRequestException
                ResourceQuotaExceededException; ThrottlingException ``error`` is
                ``AppIntegrationsInvalidRequestException | AccessDeniedException | DuplicateResourceException |
                ResourceQuotaExceededException | InternalServiceError | RawError``."""
        return unwrap(await self._with_raw_response.create_data_integration(body=body, request_options=request_options))

    async def delete_data_integration(
        self, data_integration_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the DataIntegration. Only DataIntegrations that don't have any DataIntegrationAssociations can be
        deleted. Deleting a DataIntegration also deletes the underlying Amazon AppFlow flow and service linked role. You
        cannot create a DataIntegration association for a DataIntegration that has been previously associated. Use a
        different DataIntegration, or recreate the DataIntegration using the CreateDataIntegration API.

        Args:
            data_integration_identifier: A unique identifier for the DataIntegration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_data_integration(
                data_integration_identifier, request_options=request_options
            ),
        )

    async def get_data_integration(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDataIntegrationResponse:
        """Returns information about the DataIntegration. You cannot create a DataIntegration association for a
        DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the
        DataIntegration using the CreateDataIntegration API.

        Args:
            identifier: A unique identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(await self._with_raw_response.get_data_integration(identifier, request_options=request_options))

    async def list_data_integrations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataIntegrationsResponse:
        """Returns a paginated list of DataIntegrations in the account. You cannot create a DataIntegration association
        for a DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the
        DataIntegration using the CreateDataIntegration API.

        Args:
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ThrottlingException ``error``
                is ``AppIntegrationsInvalidRequestException | AccessDeniedException | ThrottlingException |
                InternalServiceError | RawError``."""
        return unwrap(
            await self._with_raw_response.list_data_integrations(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_data_integration(
        self,
        identifier: str,
        *,
        body: (
            DataIntegrationsRequestUpdateDataIntegration | DataIntegrationsRequestUpdateDataIntegrationDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the description of a DataIntegration. You cannot create a DataIntegration association for a
        DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the
        DataIntegration using the CreateDataIntegration API.

        Args:
            identifier: A unique identifier for the DataIntegration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(
            await self._with_raw_response.update_data_integration(
                identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDataintegrationsWithRawResponse:
        return self._with_raw_response


class DataintegrationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_data_integration(
        self,
        *,
        body: DataIntegrationsRequest | DataIntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataIntegrationResponse, CreateDataIntegrationErrorBody]:
        """Creates and persists a DataIntegration resource. You cannot create a DataIntegration association for a
        DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the
        DataIntegration using the CreateDataIntegration API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_applications_api("/dataIntegrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataIntegrationsRequest | DataIntegrationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDataIntegrationResponse],
            error_mapper=create_data_integration_error_mapper,
            request_options=request_options,
        )

    def delete_data_integration(
        self, data_integration_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDataIntegrationErrorBody]:
        """Deletes the DataIntegration. Only DataIntegrations that don't have any DataIntegrationAssociations can be
        deleted. Deleting a DataIntegration also deletes the underlying Amazon AppFlow flow and service linked role. You
        cannot create a DataIntegration association for a DataIntegration that has been previously associated. Use a
        different DataIntegration, or recreate the DataIntegration using the CreateDataIntegration API.

        Args:
            data_integration_identifier: A unique identifier for the DataIntegration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_applications_api(
                "/dataIntegrations/{DataIntegrationIdentifier}"
            ),
            path_params=[param[str]("DataIntegrationIdentifier", data_integration_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_data_integration_error_mapper,
            request_options=request_options,
        )

    def get_data_integration(
        self, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataIntegrationResponse, GetDataIntegrationErrorBody]:
        """Returns information about the DataIntegration. You cannot create a DataIntegration association for a
        DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the
        DataIntegration using the CreateDataIntegration API.

        Args:
            identifier: A unique identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api("/dataIntegrations/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataIntegrationResponse],
            error_mapper=get_data_integration_error_mapper,
            request_options=request_options,
        )

    def list_data_integrations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataIntegrationsResponse, ListDataIntegrationsErrorBody]:
        """Returns a paginated list of DataIntegrations in the account. You cannot create a DataIntegration association
        for a DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the
        DataIntegration using the CreateDataIntegration API.

        Args:
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api("/dataIntegrations"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataIntegrationsResponse],
            error_mapper=list_data_integrations_error_mapper,
            request_options=request_options,
        )

    def update_data_integration(
        self,
        identifier: str,
        *,
        body: (
            DataIntegrationsRequestUpdateDataIntegration | DataIntegrationsRequestUpdateDataIntegrationDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateDataIntegrationErrorBody]:
        """Updates the description of a DataIntegration. You cannot create a DataIntegration association for a
        DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the
        DataIntegration using the CreateDataIntegration API.

        Args:
            identifier: A unique identifier for the DataIntegration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_connect_service_applications_api("/dataIntegrations/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DataIntegrationsRequestUpdateDataIntegration | DataIntegrationsRequestUpdateDataIntegrationDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_data_integration_error_mapper,
            request_options=request_options,
        )


class AsyncDataintegrationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_data_integration(
        self,
        *,
        body: DataIntegrationsRequest | DataIntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataIntegrationResponse, CreateDataIntegrationErrorBody]:
        """Creates and persists a DataIntegration resource. You cannot create a DataIntegration association for a
        DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the
        DataIntegration using the CreateDataIntegration API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_applications_api("/dataIntegrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataIntegrationsRequest | DataIntegrationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDataIntegrationResponse],
            error_mapper=create_data_integration_error_mapper,
            request_options=request_options,
        )

    async def delete_data_integration(
        self, data_integration_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDataIntegrationErrorBody]:
        """Deletes the DataIntegration. Only DataIntegrations that don't have any DataIntegrationAssociations can be
        deleted. Deleting a DataIntegration also deletes the underlying Amazon AppFlow flow and service linked role. You
        cannot create a DataIntegration association for a DataIntegration that has been previously associated. Use a
        different DataIntegration, or recreate the DataIntegration using the CreateDataIntegration API.

        Args:
            data_integration_identifier: A unique identifier for the DataIntegration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_applications_api(
                "/dataIntegrations/{DataIntegrationIdentifier}"
            ),
            path_params=[param[str]("DataIntegrationIdentifier", data_integration_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_data_integration_error_mapper,
            request_options=request_options,
        )

    async def get_data_integration(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataIntegrationResponse, GetDataIntegrationErrorBody]:
        """Returns information about the DataIntegration. You cannot create a DataIntegration association for a
        DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the
        DataIntegration using the CreateDataIntegration API.

        Args:
            identifier: A unique identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api("/dataIntegrations/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataIntegrationResponse],
            error_mapper=get_data_integration_error_mapper,
            request_options=request_options,
        )

    async def list_data_integrations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataIntegrationsResponse, ListDataIntegrationsErrorBody]:
        """Returns a paginated list of DataIntegrations in the account. You cannot create a DataIntegration association
        for a DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the
        DataIntegration using the CreateDataIntegration API.

        Args:
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api("/dataIntegrations"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataIntegrationsResponse],
            error_mapper=list_data_integrations_error_mapper,
            request_options=request_options,
        )

    async def update_data_integration(
        self,
        identifier: str,
        *,
        body: (
            DataIntegrationsRequestUpdateDataIntegration | DataIntegrationsRequestUpdateDataIntegrationDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateDataIntegrationErrorBody]:
        """Updates the description of a DataIntegration. You cannot create a DataIntegration association for a
        DataIntegration that has been previously associated. Use a different DataIntegration, or recreate the
        DataIntegration using the CreateDataIntegration API.

        Args:
            identifier: A unique identifier for the DataIntegration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_connect_service_applications_api("/dataIntegrations/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DataIntegrationsRequestUpdateDataIntegration | DataIntegrationsRequestUpdateDataIntegrationDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_data_integration_error_mapper,
            request_options=request_options,
        )
