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
from ..errors.create_recommender_error import CreateRecommenderErrorBody, create_recommender_error_mapper
from ..errors.delete_recommender_error import DeleteRecommenderErrorBody, delete_recommender_error_mapper
from ..errors.get_recommender_error import GetRecommenderErrorBody, get_recommender_error_mapper
from ..errors.list_recommenders_error import ListRecommendersErrorBody, list_recommenders_error_mapper
from ..errors.update_recommender_error import UpdateRecommenderErrorBody, update_recommender_error_mapper
from ..models.create_recommender_response import CreateRecommenderResponse
from ..models.domains_recommenders_request import DomainsRecommendersRequest, DomainsRecommendersRequestDict
from ..models.domains_recommenders_request_update_recommender import (
    DomainsRecommendersRequestUpdateRecommender,
    DomainsRecommendersRequestUpdateRecommenderDict,
)
from ..models.get_recommender_response import GetRecommenderResponse
from ..models.list_recommenders_response import ListRecommendersResponse
from ..models.update_recommender_response import UpdateRecommenderResponse
from ..server.server import Server


class Recommenders:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RecommendersWithRawResponse(client, server, auth)

    def create_recommender(
        self,
        domain_name: str,
        recommender_name: str,
        *,
        body: DomainsRecommendersRequest | DomainsRecommendersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRecommenderResponse:
        """Creates a recommender

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender.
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
            self._with_raw_response.create_recommender(
                domain_name, recommender_name, body=body, request_options=request_options
            ),
        )

    def delete_recommender(
        self, domain_name: str, recommender_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a recommender.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The recommender name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_recommender(domain_name, recommender_name, request_options=request_options)
        )

    def get_recommender(
        self,
        domain_name: str,
        recommender_name: str,
        *,
        training_metrics_count: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetRecommenderResponse:
        """Retrieves a recommender.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender.
            training_metrics_count: The number of training metrics to retrieve for the recommender.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_recommender(
                domain_name,
                recommender_name,
                training_metrics_count=training_metrics_count,
                request_options=request_options,
            ),
        )

    def list_recommenders(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRecommendersResponse:
        """Returns a list of recommenders in the specified domain.

        Args:
            domain_name: The unique name of the domain.
            max_results: The maximum number of recommenders to return in the response. The default value is 100.
            next_token: A token received from a previous ListRecommenders call to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_recommenders(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_recommender(
        self,
        domain_name: str,
        recommender_name: str,
        *,
        body: (
            DomainsRecommendersRequestUpdateRecommender | DomainsRecommendersRequestUpdateRecommenderDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRecommenderResponse:
        """Updates the properties of an existing recommender, allowing you to modify its configuration and description.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender to update.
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
            self._with_raw_response.update_recommender(
                domain_name, recommender_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RecommendersWithRawResponse:
        return self._with_raw_response


class AsyncRecommenders:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRecommendersWithRawResponse(client, server, auth)

    async def create_recommender(
        self,
        domain_name: str,
        recommender_name: str,
        *,
        body: DomainsRecommendersRequest | DomainsRecommendersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRecommenderResponse:
        """Creates a recommender

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender.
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
            await self._with_raw_response.create_recommender(
                domain_name, recommender_name, body=body, request_options=request_options
            ),
        )

    async def delete_recommender(
        self, domain_name: str, recommender_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a recommender.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The recommender name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_recommender(
                domain_name, recommender_name, request_options=request_options
            ),
        )

    async def get_recommender(
        self,
        domain_name: str,
        recommender_name: str,
        *,
        training_metrics_count: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRecommenderResponse:
        """Retrieves a recommender.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender.
            training_metrics_count: The number of training metrics to retrieve for the recommender.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_recommender(
                domain_name,
                recommender_name,
                training_metrics_count=training_metrics_count,
                request_options=request_options,
            ),
        )

    async def list_recommenders(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRecommendersResponse:
        """Returns a list of recommenders in the specified domain.

        Args:
            domain_name: The unique name of the domain.
            max_results: The maximum number of recommenders to return in the response. The default value is 100.
            next_token: A token received from a previous ListRecommenders call to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_recommenders(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_recommender(
        self,
        domain_name: str,
        recommender_name: str,
        *,
        body: (
            DomainsRecommendersRequestUpdateRecommender | DomainsRecommendersRequestUpdateRecommenderDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRecommenderResponse:
        """Updates the properties of an existing recommender, allowing you to modify its configuration and description.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender to update.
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
            await self._with_raw_response.update_recommender(
                domain_name, recommender_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRecommendersWithRawResponse:
        return self._with_raw_response


class RecommendersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_recommender(
        self,
        domain_name: str,
        recommender_name: str,
        *,
        body: DomainsRecommendersRequest | DomainsRecommendersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRecommenderResponse, CreateRecommenderErrorBody]:
        """Creates a recommender

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/recommenders/{RecommenderName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RecommenderName", recommender_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsRecommendersRequest | DomainsRecommendersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRecommenderResponse],
            error_mapper=create_recommender_error_mapper,
            request_options=request_options,
        )

    def delete_recommender(
        self, domain_name: str, recommender_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteRecommenderErrorBody]:
        """Deletes a recommender.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The recommender name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/recommenders/{RecommenderName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RecommenderName", recommender_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_recommender_error_mapper,
            request_options=request_options,
        )

    def get_recommender(
        self,
        domain_name: str,
        recommender_name: str,
        *,
        training_metrics_count: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRecommenderResponse, GetRecommenderErrorBody]:
        """Retrieves a recommender.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender.
            training_metrics_count: The number of training metrics to retrieve for the recommender.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/recommenders/{RecommenderName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RecommenderName", recommender_name)],
            query_params=[param[int | None]("training-metrics-count", training_metrics_count)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRecommenderResponse],
            error_mapper=get_recommender_error_mapper,
            request_options=request_options,
        )

    def list_recommenders(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecommendersResponse, ListRecommendersErrorBody]:
        """Returns a list of recommenders in the specified domain.

        Args:
            domain_name: The unique name of the domain.
            max_results: The maximum number of recommenders to return in the response. The default value is 100.
            next_token: A token received from a previous ListRecommenders call to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/recommenders"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("max-results", max_results), param[str | None]("next-token", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRecommendersResponse],
            error_mapper=list_recommenders_error_mapper,
            request_options=request_options,
        )

    def update_recommender(
        self,
        domain_name: str,
        recommender_name: str,
        *,
        body: (
            DomainsRecommendersRequestUpdateRecommender | DomainsRecommendersRequestUpdateRecommenderDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRecommenderResponse, UpdateRecommenderErrorBody]:
        """Updates the properties of an existing recommender, allowing you to modify its configuration and description.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/domains/{DomainName}/recommenders/{RecommenderName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RecommenderName", recommender_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DomainsRecommendersRequestUpdateRecommender | DomainsRecommendersRequestUpdateRecommenderDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRecommenderResponse],
            error_mapper=update_recommender_error_mapper,
            request_options=request_options,
        )


class AsyncRecommendersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_recommender(
        self,
        domain_name: str,
        recommender_name: str,
        *,
        body: DomainsRecommendersRequest | DomainsRecommendersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRecommenderResponse, CreateRecommenderErrorBody]:
        """Creates a recommender

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/recommenders/{RecommenderName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RecommenderName", recommender_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsRecommendersRequest | DomainsRecommendersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRecommenderResponse],
            error_mapper=create_recommender_error_mapper,
            request_options=request_options,
        )

    async def delete_recommender(
        self, domain_name: str, recommender_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteRecommenderErrorBody]:
        """Deletes a recommender.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The recommender name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/recommenders/{RecommenderName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RecommenderName", recommender_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_recommender_error_mapper,
            request_options=request_options,
        )

    async def get_recommender(
        self,
        domain_name: str,
        recommender_name: str,
        *,
        training_metrics_count: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRecommenderResponse, GetRecommenderErrorBody]:
        """Retrieves a recommender.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender.
            training_metrics_count: The number of training metrics to retrieve for the recommender.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/recommenders/{RecommenderName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RecommenderName", recommender_name)],
            query_params=[param[int | None]("training-metrics-count", training_metrics_count)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRecommenderResponse],
            error_mapper=get_recommender_error_mapper,
            request_options=request_options,
        )

    async def list_recommenders(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecommendersResponse, ListRecommendersErrorBody]:
        """Returns a list of recommenders in the specified domain.

        Args:
            domain_name: The unique name of the domain.
            max_results: The maximum number of recommenders to return in the response. The default value is 100.
            next_token: A token received from a previous ListRecommenders call to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/recommenders"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("max-results", max_results), param[str | None]("next-token", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRecommendersResponse],
            error_mapper=list_recommenders_error_mapper,
            request_options=request_options,
        )

    async def update_recommender(
        self,
        domain_name: str,
        recommender_name: str,
        *,
        body: (
            DomainsRecommendersRequestUpdateRecommender | DomainsRecommendersRequestUpdateRecommenderDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRecommenderResponse, UpdateRecommenderErrorBody]:
        """Updates the properties of an existing recommender, allowing you to modify its configuration and description.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/domains/{DomainName}/recommenders/{RecommenderName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RecommenderName", recommender_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DomainsRecommendersRequestUpdateRecommender | DomainsRecommendersRequestUpdateRecommenderDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRecommenderResponse],
            error_mapper=update_recommender_error_mapper,
            request_options=request_options,
        )
