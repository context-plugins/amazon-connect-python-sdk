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
from ..errors.create_recommender_filter_error import (
    CreateRecommenderFilterErrorBody,
    create_recommender_filter_error_mapper,
)
from ..errors.delete_recommender_filter_error import (
    DeleteRecommenderFilterErrorBody,
    delete_recommender_filter_error_mapper,
)
from ..errors.get_recommender_filter_error import GetRecommenderFilterErrorBody, get_recommender_filter_error_mapper
from ..errors.list_recommender_filters_error import (
    ListRecommenderFiltersErrorBody,
    list_recommender_filters_error_mapper,
)
from ..models.create_recommender_filter_response import CreateRecommenderFilterResponse
from ..models.delete_recommender_filter_response import DeleteRecommenderFilterResponse
from ..models.domains_recommender_filters_request import (
    DomainsRecommenderFiltersRequest,
    DomainsRecommenderFiltersRequestDict,
)
from ..models.get_recommender_filter_response import GetRecommenderFilterResponse
from ..models.list_recommender_filters_response import ListRecommenderFiltersResponse
from ..server.server import Server


class RecommenderFilters:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RecommenderFiltersWithRawResponse(client, server, auth)

    def create_recommender_filter(
        self,
        domain_name: str,
        recommender_filter_name: str,
        *,
        body: DomainsRecommenderFiltersRequest | DomainsRecommenderFiltersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRecommenderFilterResponse:
        """Creates a recommender filter. A recommender filter specifies which items to include or exclude from
        recommendations.

        Args:
            domain_name: The unique name of the domain.
            recommender_filter_name: The name of the recommender filter. The name must be unique within the domain.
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
            self._with_raw_response.create_recommender_filter(
                domain_name, recommender_filter_name, body=body, request_options=request_options
            ),
        )

    def delete_recommender_filter(
        self, domain_name: str, recommender_filter_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteRecommenderFilterResponse:
        """Deletes a recommender filter from a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_filter_name: The name of the recommender filter to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_recommender_filter(
                domain_name, recommender_filter_name, request_options=request_options
            ),
        )

    def get_recommender_filter(
        self, domain_name: str, recommender_filter_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetRecommenderFilterResponse:
        """Retrieves information about a specific recommender filter in a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_filter_name: The name of the recommender filter to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_recommender_filter(
                domain_name, recommender_filter_name, request_options=request_options
            ),
        )

    def list_recommender_filters(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRecommenderFiltersResponse:
        """Returns a list of recommender filters in the specified domain.

        Args:
            domain_name: The unique name of the domain.
            max_results: The maximum number of recommender filters to return in the response. The default value is 100.
            next_token: A token received from a previous ListRecommenderFilters call to retrieve the next page of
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
            self._with_raw_response.list_recommender_filters(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RecommenderFiltersWithRawResponse:
        return self._with_raw_response


class AsyncRecommenderFilters:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRecommenderFiltersWithRawResponse(client, server, auth)

    async def create_recommender_filter(
        self,
        domain_name: str,
        recommender_filter_name: str,
        *,
        body: DomainsRecommenderFiltersRequest | DomainsRecommenderFiltersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRecommenderFilterResponse:
        """Creates a recommender filter. A recommender filter specifies which items to include or exclude from
        recommendations.

        Args:
            domain_name: The unique name of the domain.
            recommender_filter_name: The name of the recommender filter. The name must be unique within the domain.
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
            await self._with_raw_response.create_recommender_filter(
                domain_name, recommender_filter_name, body=body, request_options=request_options
            ),
        )

    async def delete_recommender_filter(
        self,
        domain_name: str,
        recommender_filter_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteRecommenderFilterResponse:
        """Deletes a recommender filter from a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_filter_name: The name of the recommender filter to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_recommender_filter(
                domain_name, recommender_filter_name, request_options=request_options
            ),
        )

    async def get_recommender_filter(
        self,
        domain_name: str,
        recommender_filter_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRecommenderFilterResponse:
        """Retrieves information about a specific recommender filter in a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_filter_name: The name of the recommender filter to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_recommender_filter(
                domain_name, recommender_filter_name, request_options=request_options
            ),
        )

    async def list_recommender_filters(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRecommenderFiltersResponse:
        """Returns a list of recommender filters in the specified domain.

        Args:
            domain_name: The unique name of the domain.
            max_results: The maximum number of recommender filters to return in the response. The default value is 100.
            next_token: A token received from a previous ListRecommenderFilters call to retrieve the next page of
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
            await self._with_raw_response.list_recommender_filters(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRecommenderFiltersWithRawResponse:
        return self._with_raw_response


class RecommenderFiltersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_recommender_filter(
        self,
        domain_name: str,
        recommender_filter_name: str,
        *,
        body: DomainsRecommenderFiltersRequest | DomainsRecommenderFiltersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRecommenderFilterResponse, CreateRecommenderFilterErrorBody]:
        """Creates a recommender filter. A recommender filter specifies which items to include or exclude from
        recommendations.

        Args:
            domain_name: The unique name of the domain.
            recommender_filter_name: The name of the recommender filter. The name must be unique within the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/recommender-filters/{RecommenderFilterName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("RecommenderFilterName", recommender_filter_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsRecommenderFiltersRequest | DomainsRecommenderFiltersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRecommenderFilterResponse],
            error_mapper=create_recommender_filter_error_mapper,
            request_options=request_options,
        )

    def delete_recommender_filter(
        self, domain_name: str, recommender_filter_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteRecommenderFilterResponse, DeleteRecommenderFilterErrorBody]:
        """Deletes a recommender filter from a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_filter_name: The name of the recommender filter to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/recommender-filters/{RecommenderFilterName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("RecommenderFilterName", recommender_filter_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteRecommenderFilterResponse],
            error_mapper=delete_recommender_filter_error_mapper,
            request_options=request_options,
        )

    def get_recommender_filter(
        self, domain_name: str, recommender_filter_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetRecommenderFilterResponse, GetRecommenderFilterErrorBody]:
        """Retrieves information about a specific recommender filter in a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_filter_name: The name of the recommender filter to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/recommender-filters/{RecommenderFilterName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("RecommenderFilterName", recommender_filter_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRecommenderFilterResponse],
            error_mapper=get_recommender_filter_error_mapper,
            request_options=request_options,
        )

    def list_recommender_filters(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecommenderFiltersResponse, ListRecommenderFiltersErrorBody]:
        """Returns a list of recommender filters in the specified domain.

        Args:
            domain_name: The unique name of the domain.
            max_results: The maximum number of recommender filters to return in the response. The default value is 100.
            next_token: A token received from a previous ListRecommenderFilters call to retrieve the next page of
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/recommender-filters"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("max-results", max_results), param[str | None]("next-token", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRecommenderFiltersResponse],
            error_mapper=list_recommender_filters_error_mapper,
            request_options=request_options,
        )


class AsyncRecommenderFiltersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_recommender_filter(
        self,
        domain_name: str,
        recommender_filter_name: str,
        *,
        body: DomainsRecommenderFiltersRequest | DomainsRecommenderFiltersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRecommenderFilterResponse, CreateRecommenderFilterErrorBody]:
        """Creates a recommender filter. A recommender filter specifies which items to include or exclude from
        recommendations.

        Args:
            domain_name: The unique name of the domain.
            recommender_filter_name: The name of the recommender filter. The name must be unique within the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/recommender-filters/{RecommenderFilterName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("RecommenderFilterName", recommender_filter_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsRecommenderFiltersRequest | DomainsRecommenderFiltersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRecommenderFilterResponse],
            error_mapper=create_recommender_filter_error_mapper,
            request_options=request_options,
        )

    async def delete_recommender_filter(
        self,
        domain_name: str,
        recommender_filter_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteRecommenderFilterResponse, DeleteRecommenderFilterErrorBody]:
        """Deletes a recommender filter from a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_filter_name: The name of the recommender filter to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/recommender-filters/{RecommenderFilterName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("RecommenderFilterName", recommender_filter_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteRecommenderFilterResponse],
            error_mapper=delete_recommender_filter_error_mapper,
            request_options=request_options,
        )

    async def get_recommender_filter(
        self,
        domain_name: str,
        recommender_filter_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRecommenderFilterResponse, GetRecommenderFilterErrorBody]:
        """Retrieves information about a specific recommender filter in a domain.

        Args:
            domain_name: The unique name of the domain.
            recommender_filter_name: The name of the recommender filter to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/recommender-filters/{RecommenderFilterName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("RecommenderFilterName", recommender_filter_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRecommenderFilterResponse],
            error_mapper=get_recommender_filter_error_mapper,
            request_options=request_options,
        )

    async def list_recommender_filters(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecommenderFiltersResponse, ListRecommenderFiltersErrorBody]:
        """Returns a list of recommender filters in the specified domain.

        Args:
            domain_name: The unique name of the domain.
            max_results: The maximum number of recommender filters to return in the response. The default value is 100.
            next_token: A token received from a previous ListRecommenderFilters call to retrieve the next page of
                results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/recommender-filters"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("max-results", max_results), param[str | None]("next-token", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRecommenderFiltersResponse],
            error_mapper=list_recommender_filters_error_mapper,
            request_options=request_options,
        )
