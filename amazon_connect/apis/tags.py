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
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_tags_for_resource1_error import ListTagsForResource1ErrorBody, list_tags_for_resource1_error_mapper
from ..errors.list_tags_for_resource_amazon_connect_service_tags_api_error import (
    ListTagsForResourceAmazonConnectServiceTagsApiErrorBody,
    list_tags_for_resource_amazon_connect_service_tags_api_error_mapper,
)
from ..errors.list_tags_for_resource_amazon_connect_service_tags_api_post_error import (
    ListTagsForResourceAmazonConnectServiceTagsApiPostErrorBody,
    list_tags_for_resource_amazon_connect_service_tags_api_post_error_mapper,
)
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.tag_resource1_error import TagResource1ErrorBody, tag_resource1_error_mapper
from ..errors.tag_resource_amazon_connect_service_tags_api_error import (
    TagResourceAmazonConnectServiceTagsApiErrorBody,
    tag_resource_amazon_connect_service_tags_api_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource1_error import UntagResource1ErrorBody, untag_resource1_error_mapper
from ..errors.untag_resource_amazon_connect_service_tags_api_error import (
    UntagResourceAmazonConnectServiceTagsApiErrorBody,
    untag_resource_amazon_connect_service_tags_api_error_mapper,
)
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.cases_list_tags_for_resource_response import CasesListTagsForResourceResponse
from ..models.connect_campaigns_list_tags_for_resource_response import ConnectCampaignsListTagsForResourceResponse
from ..models.enums.x_amz_target_amazon_connect_service_tags_api import XAmzTargetAmazonConnectServiceTagsApiOrStr
from ..models.list_tags_for_resource_response import ListTagsForResourceResponse
from ..models.tags_request import TagsRequest, TagsRequestDict
from ..models.tags_request_tag_resource import TagsRequestTagResource, TagsRequestTagResourceDict
from ..models.v2_tags_request import V2TagsRequest, V2TagsRequestDict
from ..server.server import Server


class Tags:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagsWithRawResponse(client, server, auth)

    def list_tags_for_resource(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ListTagsForResourceResponse:
        """Lists the tags for the specified resource. For sample policies that use tags, see Connect Customer
        Identity-Based Policy Examples in the Connect Customer Administrator Guide.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource. All Connect Customer resources (instances,
                queues, flows, routing profiles, etc) have an ARN. To locate the ARN for an instance, for example, see
                Find your Connect Customer instance ID/ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(resource_arn, request_options=request_options))

    def list_tags_for_resource1(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ConnectCampaignsListTagsForResourceResponse:
        """List tags for a resource.

        Args:
            arn: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource1(arn, request_options=request_options))

    def list_tags_for_resource_amazon_connect_service_tags_api(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CasesListTagsForResourceResponse:
        """Lists tags for a resource.

        Args:
            arn: The Amazon Resource Name (ARN)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException |
                CasesResourceNotFoundException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_tags_for_resource_amazon_connect_service_tags_api(
                arn, request_options=request_options
            ),
        )

    def list_tags_for_resource_amazon_connect_service_tags_api_post(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceTagsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all tags associated with a specified Voice ID resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_tags_for_resource_amazon_connect_service_tags_api_post(
                x_amz_target, request_options=request_options
            ),
        )

    def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Adds the specified tags to the specified resource. Some of the supported resource types are agents, routing
        profiles, queues, quick connects, flows, agent statuses, hours of operation, phone numbers, security profiles,
        task templates, and custom metrics. For a complete list, see Tagging resources in Connect Customer. For sample
        policies that use tags, see Connect Customer Identity-Based Policy Examples in the Connect Customer
        Administrator Guide.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource(resource_arn, body=body, request_options=request_options))

    def tag_resource1(
        self,
        arn: str,
        *,
        body: V2TagsRequest | V2TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Tag a resource.

        Args:
            arn: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource1(arn, body=body, request_options=request_options))

    def tag_resource_amazon_connect_service_tags_api(
        self,
        arn: str,
        *,
        body: TagsRequestTagResource | TagsRequestTagResourceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Adds tags to a resource.

        Args:
            arn: The Amazon Resource Name (ARN)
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
            self._with_raw_response.tag_resource_amazon_connect_service_tags_api(
                arn, body=body, request_options=request_options
            ),
        )

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Removes the specified tags from the specified resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource.
            tag_keys: The tag keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options))

    def untag_resource1(
        self, arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Untag a resource.

        Args:
            arn: Value sent with the request.
            tag_keys: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.untag_resource1(arn, tag_keys, request_options=request_options))

    def untag_resource_amazon_connect_service_tags_api(
        self, arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Untags a resource.

        Args:
            arn: The Amazon Resource Name (ARN)
            tag_keys: List of tag keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException |
                CasesResourceNotFoundException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.untag_resource_amazon_connect_service_tags_api(
                arn, tag_keys, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TagsWithRawResponse:
        return self._with_raw_response


class AsyncTags:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagsWithRawResponse(client, server, auth)

    async def list_tags_for_resource(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListTagsForResourceResponse:
        """Lists the tags for the specified resource. For sample policies that use tags, see Connect Customer
        Identity-Based Policy Examples in the Connect Customer Administrator Guide.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource. All Connect Customer resources (instances,
                queues, flows, routing profiles, etc) have an ARN. To locate the ARN for an instance, for example, see
                Find your Connect Customer instance ID/ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(resource_arn, request_options=request_options)
        )

    async def list_tags_for_resource1(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ConnectCampaignsListTagsForResourceResponse:
        """List tags for a resource.

        Args:
            arn: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_tags_for_resource1(arn, request_options=request_options))

    async def list_tags_for_resource_amazon_connect_service_tags_api(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CasesListTagsForResourceResponse:
        """Lists tags for a resource.

        Args:
            arn: The Amazon Resource Name (ARN)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException |
                CasesResourceNotFoundException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource_amazon_connect_service_tags_api(
                arn, request_options=request_options
            ),
        )

    async def list_tags_for_resource_amazon_connect_service_tags_api_post(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceTagsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all tags associated with a specified Voice ID resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource_amazon_connect_service_tags_api_post(
                x_amz_target, request_options=request_options
            ),
        )

    async def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Adds the specified tags to the specified resource. Some of the supported resource types are agents, routing
        profiles, queues, quick connects, flows, agent statuses, hours of operation, phone numbers, security profiles,
        task templates, and custom metrics. For a complete list, see Tagging resources in Connect Customer. For sample
        policies that use tags, see Connect Customer Identity-Based Policy Examples in the Connect Customer
        Administrator Guide.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource(resource_arn, body=body, request_options=request_options)
        )

    async def tag_resource1(
        self,
        arn: str,
        *,
        body: V2TagsRequest | V2TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Tag a resource.

        Args:
            arn: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.tag_resource1(arn, body=body, request_options=request_options))

    async def tag_resource_amazon_connect_service_tags_api(
        self,
        arn: str,
        *,
        body: TagsRequestTagResource | TagsRequestTagResourceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Adds tags to a resource.

        Args:
            arn: The Amazon Resource Name (ARN)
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
            await self._with_raw_response.tag_resource_amazon_connect_service_tags_api(
                arn, body=body, request_options=request_options
            ),
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Removes the specified tags from the specified resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource.
            tag_keys: The tag keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options)
        )

    async def untag_resource1(
        self, arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Untag a resource.

        Args:
            arn: Value sent with the request.
            tag_keys: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.untag_resource1(arn, tag_keys, request_options=request_options))

    async def untag_resource_amazon_connect_service_tags_api(
        self, arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Untags a resource.

        Args:
            arn: The Amazon Resource Name (ARN)
            tag_keys: List of tag keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException |
                CasesResourceNotFoundException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource_amazon_connect_service_tags_api(
                arn, tag_keys, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTagsWithRawResponse:
        return self._with_raw_response


class TagsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_tags_for_resource(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]:
        """Lists the tags for the specified resource. For sample policies that use tags, see Connect Customer
        Identity-Based Policy Examples in the Connect Customer Administrator Guide.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource. All Connect Customer resources (instances,
                queues, flows, routing profiles, etc) have an ARN. To locate the ARN for an instance, for example, see
                Find your Connect Customer instance ID/ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource1(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ConnectCampaignsListTagsForResourceResponse, ListTagsForResource1ErrorBody]:
        """List tags for a resource.

        Args:
            arn: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/tags/{arn}"),
            path_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ConnectCampaignsListTagsForResourceResponse],
            error_mapper=list_tags_for_resource1_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource_amazon_connect_service_tags_api(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CasesListTagsForResourceResponse, ListTagsForResourceAmazonConnectServiceTagsApiErrorBody]:
        """Lists tags for a resource.

        Args:
            arn: The Amazon Resource Name (ARN)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/tags/{arn}"),
            path_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CasesListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_amazon_connect_service_tags_api_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource_amazon_connect_service_tags_api_post(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceTagsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceAmazonConnectServiceTagsApiPostErrorBody]:
        """Lists all tags associated with a specified Voice ID resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetAmazonConnectServiceTagsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_amazon_connect_service_tags_api_post_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, TagResourceErrorBody]:
        """Adds the specified tags to the specified resource. Some of the supported resource types are agents, routing
        profiles, queues, quick connects, flows, agent statuses, hours of operation, phone numbers, security profiles,
        task templates, and custom metrics. For a complete list, see Tagging resources in Connect Customer. For sample
        policies that use tags, see Connect Customer Identity-Based Policy Examples in the Connect Customer
        Administrator Guide.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource1(
        self,
        arn: str,
        *,
        body: V2TagsRequest | V2TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, TagResource1ErrorBody]:
        """Tag a resource.

        Args:
            arn: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/tags/{arn}"),
            path_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2TagsRequest | V2TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=tag_resource1_error_mapper,
            request_options=request_options,
        )

    def tag_resource_amazon_connect_service_tags_api(
        self,
        arn: str,
        *,
        body: TagsRequestTagResource | TagsRequestTagResourceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, TagResourceAmazonConnectServiceTagsApiErrorBody]:
        """Adds tags to a resource.

        Args:
            arn: The Amazon Resource Name (ARN)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/tags/{arn}"),
            path_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequestTagResource | TagsRequestTagResourceDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=tag_resource_amazon_connect_service_tags_api_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, UntagResourceErrorBody]:
        """Removes the specified tags from the specified resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource.
            tag_keys: The tag keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource1(
        self, arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, UntagResource1ErrorBody]:
        """Untag a resource.

        Args:
            arn: Value sent with the request.
            tag_keys: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/tags/{arn}"),
            path_params=[param[str]("arn", arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=untag_resource1_error_mapper,
            request_options=request_options,
        )

    def untag_resource_amazon_connect_service_tags_api(
        self, arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, UntagResourceAmazonConnectServiceTagsApiErrorBody]:
        """Untags a resource.

        Args:
            arn: The Amazon Resource Name (ARN)
            tag_keys: List of tag keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/tags/{arn}"),
            path_params=[param[str]("arn", arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=untag_resource_amazon_connect_service_tags_api_error_mapper,
            request_options=request_options,
        )


class AsyncTagsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_tags_for_resource(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]:
        """Lists the tags for the specified resource. For sample policies that use tags, see Connect Customer
        Identity-Based Policy Examples in the Connect Customer Administrator Guide.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource. All Connect Customer resources (instances,
                queues, flows, routing profiles, etc) have an ARN. To locate the ARN for an instance, for example, see
                Find your Connect Customer instance ID/ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource1(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ConnectCampaignsListTagsForResourceResponse, ListTagsForResource1ErrorBody]:
        """List tags for a resource.

        Args:
            arn: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/tags/{arn}"),
            path_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ConnectCampaignsListTagsForResourceResponse],
            error_mapper=list_tags_for_resource1_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource_amazon_connect_service_tags_api(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CasesListTagsForResourceResponse, ListTagsForResourceAmazonConnectServiceTagsApiErrorBody]:
        """Lists tags for a resource.

        Args:
            arn: The Amazon Resource Name (ARN)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/tags/{arn}"),
            path_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CasesListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_amazon_connect_service_tags_api_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource_amazon_connect_service_tags_api_post(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceTagsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceAmazonConnectServiceTagsApiPostErrorBody]:
        """Lists all tags associated with a specified Voice ID resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetAmazonConnectServiceTagsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_amazon_connect_service_tags_api_post_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, TagResourceErrorBody]:
        """Adds the specified tags to the specified resource. Some of the supported resource types are agents, routing
        profiles, queues, quick connects, flows, agent statuses, hours of operation, phone numbers, security profiles,
        task templates, and custom metrics. For a complete list, see Tagging resources in Connect Customer. For sample
        policies that use tags, see Connect Customer Identity-Based Policy Examples in the Connect Customer
        Administrator Guide.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource1(
        self,
        arn: str,
        *,
        body: V2TagsRequest | V2TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, TagResource1ErrorBody]:
        """Tag a resource.

        Args:
            arn: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/tags/{arn}"),
            path_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2TagsRequest | V2TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=tag_resource1_error_mapper,
            request_options=request_options,
        )

    async def tag_resource_amazon_connect_service_tags_api(
        self,
        arn: str,
        *,
        body: TagsRequestTagResource | TagsRequestTagResourceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, TagResourceAmazonConnectServiceTagsApiErrorBody]:
        """Adds tags to a resource.

        Args:
            arn: The Amazon Resource Name (ARN)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/tags/{arn}"),
            path_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequestTagResource | TagsRequestTagResourceDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=tag_resource_amazon_connect_service_tags_api_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, UntagResourceErrorBody]:
        """Removes the specified tags from the specified resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource.
            tag_keys: The tag keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource1(
        self, arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, UntagResource1ErrorBody]:
        """Untag a resource.

        Args:
            arn: Value sent with the request.
            tag_keys: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/tags/{arn}"),
            path_params=[param[str]("arn", arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=untag_resource1_error_mapper,
            request_options=request_options,
        )

    async def untag_resource_amazon_connect_service_tags_api(
        self, arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, UntagResourceAmazonConnectServiceTagsApiErrorBody]:
        """Untags a resource.

        Args:
            arn: The Amazon Resource Name (ARN)
            tag_keys: List of tag keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/tags/{arn}"),
            path_params=[param[str]("arn", arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=untag_resource_amazon_connect_service_tags_api_error_mapper,
            request_options=request_options,
        )
