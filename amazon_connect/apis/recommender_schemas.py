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
from ..errors.create_recommender_schema_error import (
    CreateRecommenderSchemaErrorBody,
    create_recommender_schema_error_mapper,
)
from ..errors.delete_recommender_schema_error import (
    DeleteRecommenderSchemaErrorBody,
    delete_recommender_schema_error_mapper,
)
from ..errors.get_recommender_schema_error import GetRecommenderSchemaErrorBody, get_recommender_schema_error_mapper
from ..errors.list_recommender_schemas_error import (
    ListRecommenderSchemasErrorBody,
    list_recommender_schemas_error_mapper,
)
from ..models.create_recommender_schema_response import CreateRecommenderSchemaResponse
from ..models.domains_recommender_schemas_request import (
    DomainsRecommenderSchemasRequest,
    DomainsRecommenderSchemasRequestDict,
)
from ..models.get_recommender_schema_response import GetRecommenderSchemaResponse
from ..models.list_recommender_schemas_response import ListRecommenderSchemasResponse
from ..server.server import Server


class RecommenderSchemas:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RecommenderSchemasWithRawResponse(client, server, auth)

    def create_recommender_schema(
        self,
        domain_name: str,
        recommender_schema_name: str,
        *,
        body: DomainsRecommenderSchemasRequest | DomainsRecommenderSchemasRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRecommenderSchemaResponse:
        """Creates a recommender schema. A recommender schema defines the set of data columns available for training
        recommenders and filters under a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_schema_name: The name of the recommender schema. The name must be unique within the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_recommender_schema(
                domain_name, recommender_schema_name, body=body, request_options=request_options
            ),
        )

    def delete_recommender_schema(
        self, domain_name: str, recommender_schema_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a recommender schema from a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_schema_name: The name of the recommender schema to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_recommender_schema(
                domain_name, recommender_schema_name, request_options=request_options
            ),
        )

    def get_recommender_schema(
        self, domain_name: str, recommender_schema_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetRecommenderSchemaResponse:
        """Retrieves information about a specific recommender schema in a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_schema_name: The name of the recommender schema to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_recommender_schema(
                domain_name, recommender_schema_name, request_options=request_options
            ),
        )

    def list_recommender_schemas(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRecommenderSchemasResponse:
        """Returns a list of recommender schemas in the specified domain.

        Args:
            domain_name: The unique name of the domain.
            max_results: The maximum number of recommender schemas to return in the response. The default value is 100.
            next_token: A token received from a previous ListRecommenderSchemas call to retrieve the next page of
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_recommender_schemas(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RecommenderSchemasWithRawResponse:
        return self._with_raw_response


class AsyncRecommenderSchemas:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRecommenderSchemasWithRawResponse(client, server, auth)

    async def create_recommender_schema(
        self,
        domain_name: str,
        recommender_schema_name: str,
        *,
        body: DomainsRecommenderSchemasRequest | DomainsRecommenderSchemasRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRecommenderSchemaResponse:
        """Creates a recommender schema. A recommender schema defines the set of data columns available for training
        recommenders and filters under a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_schema_name: The name of the recommender schema. The name must be unique within the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_recommender_schema(
                domain_name, recommender_schema_name, body=body, request_options=request_options
            ),
        )

    async def delete_recommender_schema(
        self,
        domain_name: str,
        recommender_schema_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a recommender schema from a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_schema_name: The name of the recommender schema to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_recommender_schema(
                domain_name, recommender_schema_name, request_options=request_options
            ),
        )

    async def get_recommender_schema(
        self,
        domain_name: str,
        recommender_schema_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRecommenderSchemaResponse:
        """Retrieves information about a specific recommender schema in a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_schema_name: The name of the recommender schema to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_recommender_schema(
                domain_name, recommender_schema_name, request_options=request_options
            ),
        )

    async def list_recommender_schemas(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRecommenderSchemasResponse:
        """Returns a list of recommender schemas in the specified domain.

        Args:
            domain_name: The unique name of the domain.
            max_results: The maximum number of recommender schemas to return in the response. The default value is 100.
            next_token: A token received from a previous ListRecommenderSchemas call to retrieve the next page of
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_recommender_schemas(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRecommenderSchemasWithRawResponse:
        return self._with_raw_response


class RecommenderSchemasWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_recommender_schema(
        self,
        domain_name: str,
        recommender_schema_name: str,
        *,
        body: DomainsRecommenderSchemasRequest | DomainsRecommenderSchemasRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRecommenderSchemaResponse, CreateRecommenderSchemaErrorBody]:
        """Creates a recommender schema. A recommender schema defines the set of data columns available for training
        recommenders and filters under a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_schema_name: The name of the recommender schema. The name must be unique within the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/recommender-schemas/{RecommenderSchemaName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("RecommenderSchemaName", recommender_schema_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsRecommenderSchemasRequest | DomainsRecommenderSchemasRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRecommenderSchemaResponse],
            error_mapper=create_recommender_schema_error_mapper,
            request_options=request_options,
        )

    def delete_recommender_schema(
        self, domain_name: str, recommender_schema_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteRecommenderSchemaErrorBody]:
        """Deletes a recommender schema from a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_schema_name: The name of the recommender schema to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/recommender-schemas/{RecommenderSchemaName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("RecommenderSchemaName", recommender_schema_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_recommender_schema_error_mapper,
            request_options=request_options,
        )

    def get_recommender_schema(
        self, domain_name: str, recommender_schema_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetRecommenderSchemaResponse, GetRecommenderSchemaErrorBody]:
        """Retrieves information about a specific recommender schema in a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_schema_name: The name of the recommender schema to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/recommender-schemas/{RecommenderSchemaName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("RecommenderSchemaName", recommender_schema_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRecommenderSchemaResponse],
            error_mapper=get_recommender_schema_error_mapper,
            request_options=request_options,
        )

    def list_recommender_schemas(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecommenderSchemasResponse, ListRecommenderSchemasErrorBody]:
        """Returns a list of recommender schemas in the specified domain.

        Args:
            domain_name: The unique name of the domain.
            max_results: The maximum number of recommender schemas to return in the response. The default value is 100.
            next_token: A token received from a previous ListRecommenderSchemas call to retrieve the next page of
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/recommender-schemas"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("max-results", max_results), param[str | None]("next-token", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRecommenderSchemasResponse],
            error_mapper=list_recommender_schemas_error_mapper,
            request_options=request_options,
        )


class AsyncRecommenderSchemasWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_recommender_schema(
        self,
        domain_name: str,
        recommender_schema_name: str,
        *,
        body: DomainsRecommenderSchemasRequest | DomainsRecommenderSchemasRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRecommenderSchemaResponse, CreateRecommenderSchemaErrorBody]:
        """Creates a recommender schema. A recommender schema defines the set of data columns available for training
        recommenders and filters under a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_schema_name: The name of the recommender schema. The name must be unique within the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/recommender-schemas/{RecommenderSchemaName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("RecommenderSchemaName", recommender_schema_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsRecommenderSchemasRequest | DomainsRecommenderSchemasRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRecommenderSchemaResponse],
            error_mapper=create_recommender_schema_error_mapper,
            request_options=request_options,
        )

    async def delete_recommender_schema(
        self,
        domain_name: str,
        recommender_schema_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteRecommenderSchemaErrorBody]:
        """Deletes a recommender schema from a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_schema_name: The name of the recommender schema to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/recommender-schemas/{RecommenderSchemaName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("RecommenderSchemaName", recommender_schema_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_recommender_schema_error_mapper,
            request_options=request_options,
        )

    async def get_recommender_schema(
        self,
        domain_name: str,
        recommender_schema_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRecommenderSchemaResponse, GetRecommenderSchemaErrorBody]:
        """Retrieves information about a specific recommender schema in a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_schema_name: The name of the recommender schema to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/recommender-schemas/{RecommenderSchemaName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("RecommenderSchemaName", recommender_schema_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRecommenderSchemaResponse],
            error_mapper=get_recommender_schema_error_mapper,
            request_options=request_options,
        )

    async def list_recommender_schemas(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecommenderSchemasResponse, ListRecommenderSchemasErrorBody]:
        """Returns a list of recommender schemas in the specified domain.

        Args:
            domain_name: The unique name of the domain.
            max_results: The maximum number of recommender schemas to return in the response. The default value is 100.
            next_token: A token received from a previous ListRecommenderSchemas call to retrieve the next page of
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/recommender-schemas"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("max-results", max_results), param[str | None]("next-token", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRecommenderSchemasResponse],
            error_mapper=list_recommender_schemas_error_mapper,
            request_options=request_options,
        )
