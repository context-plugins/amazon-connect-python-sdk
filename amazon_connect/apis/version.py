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
from ..errors.create_contact_flow_module_version_error import (
    CreateContactFlowModuleVersionErrorBody,
    create_contact_flow_module_version_error_mapper,
)
from ..errors.create_contact_flow_version_error import (
    CreateContactFlowVersionErrorBody,
    create_contact_flow_version_error_mapper,
)
from ..errors.create_view_version_error import CreateViewVersionErrorBody, create_view_version_error_mapper
from ..errors.delete_contact_flow_module_version_error import (
    DeleteContactFlowModuleVersionErrorBody,
    delete_contact_flow_module_version_error_mapper,
)
from ..errors.delete_contact_flow_version_error import (
    DeleteContactFlowVersionErrorBody,
    delete_contact_flow_version_error_mapper,
)
from ..errors.delete_view_version_error import DeleteViewVersionErrorBody, delete_view_version_error_mapper
from ..errors.list_contact_flow_module_versions_error import (
    ListContactFlowModuleVersionsErrorBody,
    list_contact_flow_module_versions_error_mapper,
)
from ..errors.list_contact_flow_versions_error import (
    ListContactFlowVersionsErrorBody,
    list_contact_flow_versions_error_mapper,
)
from ..errors.list_evaluation_form_versions_error import (
    ListEvaluationFormVersionsErrorBody,
    list_evaluation_form_versions_error_mapper,
)
from ..errors.list_view_versions_error import ListViewVersionsErrorBody, list_view_versions_error_mapper
from ..models.contact_flow_modules_version_request import (
    ContactFlowModulesVersionRequest,
    ContactFlowModulesVersionRequestDict,
)
from ..models.contact_flows_version_request import ContactFlowsVersionRequest, ContactFlowsVersionRequestDict
from ..models.create_contact_flow_module_version_response import CreateContactFlowModuleVersionResponse
from ..models.create_contact_flow_version_response import CreateContactFlowVersionResponse
from ..models.create_view_version_response import CreateViewVersionResponse
from ..models.list_contact_flow_module_versions_response import ListContactFlowModuleVersionsResponse
from ..models.list_contact_flow_versions_response import ListContactFlowVersionsResponse
from ..models.list_evaluation_form_versions_response import ListEvaluationFormVersionsResponse
from ..models.list_view_versions_response import ListViewVersionsResponse
from ..models.views_versions_request import ViewsVersionsRequest, ViewsVersionsRequestDict
from ..server.server import Server


class Version:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VersionWithRawResponse(client, server, auth)

    def create_contact_flow_module_version(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        body: ContactFlowModulesVersionRequest | ContactFlowModulesVersionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateContactFlowModuleVersionResponse:
        """Creates an immutable snapshot of a contact flow module, preserving its content and settings at a specific
        point in time for version control and rollback capabilities.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                LimitExceededException; ThrottlingException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | LimitExceededException
                | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_contact_flow_module_version(
                instance_id, contact_flow_module_id, body=body, request_options=request_options
            ),
        )

    def create_contact_flow_version(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsVersionRequest | ContactFlowsVersionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateContactFlowVersionResponse:
        """Publishes a new version of the flow provided. Versions are immutable and monotonically increasing. If the
        FlowContentSha256 provided is different from the FlowContentSha256 of the $LATEST published flow content, then
        an error is returned.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                LimitExceededException; ThrottlingException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | LimitExceededException
                | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_contact_flow_version(
                instance_id, contact_flow_id, body=body, request_options=request_options
            ),
        )

    def create_view_version(
        self,
        instance_id: str,
        view_id: str,
        *,
        body: ViewsVersionsRequest | ViewsVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateViewVersionResponse:
        """Publishes a new version of the view identifier. Versions are immutable and monotonically increasing. It
        returns the highest version if there is no change in content compared to that version. An error is displayed if
        the supplied ViewContentSha256 is different from the ViewContentSha256 of the $LATEST alias.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceInUseException ResourceNotFoundException ServiceQuotaExceededException TooManyRequestsException
                ``error`` is ``InvalidParameterException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ResourceInUseException | TooManyRequestsException | InternalServiceException
                | RawError``."""
        return unwrap(
            self._with_raw_response.create_view_version(
                instance_id, view_id, body=body, request_options=request_options
            ),
        )

    def delete_contact_flow_module_version(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        contact_flow_module_version: int,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes a specific version of a contact flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            contact_flow_module_version: The version of the flow module to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_contact_flow_module_version(
                instance_id, contact_flow_module_id, contact_flow_module_version, request_options=request_options
            ),
        )

    def delete_contact_flow_version(
        self,
        instance_id: str,
        contact_flow_id: str,
        contact_flow_version: int,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the particular version specified in flow version identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            contact_flow_version: The identifier of the flow version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_contact_flow_version(
                instance_id, contact_flow_id, contact_flow_version, request_options=request_options
            ),
        )

    def delete_view_version(
        self, instance_id: str, view_id: str, view_version: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the particular version specified in ViewVersion identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            view_version: The version number of the view.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceInUseException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ResourceInUseException
                | TooManyRequestsException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_view_version(
                instance_id, view_id, view_version, request_options=request_options
            ),
        )

    def list_contact_flow_module_versions(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListContactFlowModuleVersionsResponse:
        """Retrieves a paginated list of all versions for a specific contact flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_contact_flow_module_versions(
                instance_id,
                contact_flow_module_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_contact_flow_versions(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListContactFlowVersionsResponse:
        """Returns all the available versions for the specified Connect Customer instance and flow identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_contact_flow_versions(
                instance_id,
                contact_flow_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_evaluation_form_versions(
        self,
        instance_id: str,
        evaluation_form_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEvaluationFormVersionsResponse:
        """Lists versions of an evaluation form in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_form_id: The unique identifier for the evaluation form.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_evaluation_form_versions(
                instance_id,
                evaluation_form_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_view_versions(
        self,
        instance_id: str,
        view_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListViewVersionsResponse:
        """Returns all the available versions for the specified Connect Customer instance and view identifier. Results
        will be sorted from highest to lowest.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | TooManyRequestsException | InternalServiceException
                | RawError``."""
        return unwrap(
            self._with_raw_response.list_view_versions(
                instance_id, view_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> VersionWithRawResponse:
        return self._with_raw_response


class AsyncVersion:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVersionWithRawResponse(client, server, auth)

    async def create_contact_flow_module_version(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        body: ContactFlowModulesVersionRequest | ContactFlowModulesVersionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateContactFlowModuleVersionResponse:
        """Creates an immutable snapshot of a contact flow module, preserving its content and settings at a specific
        point in time for version control and rollback capabilities.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                LimitExceededException; ThrottlingException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | LimitExceededException
                | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_contact_flow_module_version(
                instance_id, contact_flow_module_id, body=body, request_options=request_options
            ),
        )

    async def create_contact_flow_version(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsVersionRequest | ContactFlowsVersionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateContactFlowVersionResponse:
        """Publishes a new version of the flow provided. Versions are immutable and monotonically increasing. If the
        FlowContentSha256 provided is different from the FlowContentSha256 of the $LATEST published flow content, then
        an error is returned.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                LimitExceededException; ThrottlingException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | LimitExceededException
                | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_contact_flow_version(
                instance_id, contact_flow_id, body=body, request_options=request_options
            ),
        )

    async def create_view_version(
        self,
        instance_id: str,
        view_id: str,
        *,
        body: ViewsVersionsRequest | ViewsVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateViewVersionResponse:
        """Publishes a new version of the view identifier. Versions are immutable and monotonically increasing. It
        returns the highest version if there is no change in content compared to that version. An error is displayed if
        the supplied ViewContentSha256 is different from the ViewContentSha256 of the $LATEST alias.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceInUseException ResourceNotFoundException ServiceQuotaExceededException TooManyRequestsException
                ``error`` is ``InvalidParameterException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ResourceInUseException | TooManyRequestsException | InternalServiceException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.create_view_version(
                instance_id, view_id, body=body, request_options=request_options
            ),
        )

    async def delete_contact_flow_module_version(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        contact_flow_module_version: int,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes a specific version of a contact flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            contact_flow_module_version: The version of the flow module to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_contact_flow_module_version(
                instance_id, contact_flow_module_id, contact_flow_module_version, request_options=request_options
            ),
        )

    async def delete_contact_flow_version(
        self,
        instance_id: str,
        contact_flow_id: str,
        contact_flow_version: int,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the particular version specified in flow version identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            contact_flow_version: The identifier of the flow version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_contact_flow_version(
                instance_id, contact_flow_id, contact_flow_version, request_options=request_options
            ),
        )

    async def delete_view_version(
        self,
        instance_id: str,
        view_id: str,
        view_version: int,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the particular version specified in ViewVersion identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            view_version: The version number of the view.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceInUseException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ResourceInUseException
                | TooManyRequestsException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_view_version(
                instance_id, view_id, view_version, request_options=request_options
            ),
        )

    async def list_contact_flow_module_versions(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListContactFlowModuleVersionsResponse:
        """Retrieves a paginated list of all versions for a specific contact flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_contact_flow_module_versions(
                instance_id,
                contact_flow_module_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_contact_flow_versions(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListContactFlowVersionsResponse:
        """Returns all the available versions for the specified Connect Customer instance and flow identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_contact_flow_versions(
                instance_id,
                contact_flow_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_evaluation_form_versions(
        self,
        instance_id: str,
        evaluation_form_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEvaluationFormVersionsResponse:
        """Lists versions of an evaluation form in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_form_id: The unique identifier for the evaluation form.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_evaluation_form_versions(
                instance_id,
                evaluation_form_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_view_versions(
        self,
        instance_id: str,
        view_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListViewVersionsResponse:
        """Returns all the available versions for the specified Connect Customer instance and view identifier. Results
        will be sorted from highest to lowest.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | TooManyRequestsException | InternalServiceException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.list_view_versions(
                instance_id, view_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncVersionWithRawResponse:
        return self._with_raw_response


class VersionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_contact_flow_module_version(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        body: ContactFlowModulesVersionRequest | ContactFlowModulesVersionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateContactFlowModuleVersionResponse, CreateContactFlowModuleVersionErrorBody]:
        """Creates an immutable snapshot of a contact flow module, preserving its content and settings at a specific
        point in time for version control and rollback capabilities.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/version"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowModulesVersionRequest | ContactFlowModulesVersionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateContactFlowModuleVersionResponse],
            error_mapper=create_contact_flow_module_version_error_mapper,
            request_options=request_options,
        )

    def create_contact_flow_version(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsVersionRequest | ContactFlowsVersionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateContactFlowVersionResponse, CreateContactFlowVersionErrorBody]:
        """Publishes a new version of the flow provided. Versions are immutable and monotonically increasing. If the
        FlowContentSha256 provided is different from the FlowContentSha256 of the $LATEST published flow content, then
        an error is returned.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/version"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactFlowId", contact_flow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowsVersionRequest | ContactFlowsVersionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateContactFlowVersionResponse],
            error_mapper=create_contact_flow_version_error_mapper,
            request_options=request_options,
        )

    def create_view_version(
        self,
        instance_id: str,
        view_id: str,
        *,
        body: ViewsVersionsRequest | ViewsVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateViewVersionResponse, CreateViewVersionErrorBody]:
        """Publishes a new version of the view identifier. Versions are immutable and monotonically increasing. It
        returns the highest version if there is no change in content compared to that version. An error is displayed if
        the supplied ViewContentSha256 is different from the ViewContentSha256 of the $LATEST alias.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/views/{InstanceId}/{ViewId}/versions"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ViewId", view_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ViewsVersionsRequest | ViewsVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateViewVersionResponse],
            error_mapper=create_view_version_error_mapper,
            request_options=request_options,
        )

    def delete_contact_flow_module_version(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        contact_flow_module_version: int,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteContactFlowModuleVersionErrorBody]:
        """Removes a specific version of a contact flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            contact_flow_module_version: The version of the flow module to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/version/{ContactFlowModuleVersion}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
                param[int]("ContactFlowModuleVersion", contact_flow_module_version),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_contact_flow_module_version_error_mapper,
            request_options=request_options,
        )

    def delete_contact_flow_version(
        self,
        instance_id: str,
        contact_flow_id: str,
        contact_flow_version: int,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteContactFlowVersionErrorBody]:
        """Deletes the particular version specified in flow version identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            contact_flow_version: The identifier of the flow version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/contact-flows/{InstanceId}/{ContactFlowId}/version/{ContactFlowVersion}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowId", contact_flow_id),
                param[int]("ContactFlowVersion", contact_flow_version),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_contact_flow_version_error_mapper,
            request_options=request_options,
        )

    def delete_view_version(
        self, instance_id: str, view_id: str, view_version: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteViewVersionErrorBody]:
        """Deletes the particular version specified in ViewVersion identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            view_version: The version number of the view.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/views/{InstanceId}/{ViewId}/versions/{ViewVersion}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ViewId", view_id),
                param[int]("ViewVersion", view_version),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_view_version_error_mapper,
            request_options=request_options,
        )

    def list_contact_flow_module_versions(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContactFlowModuleVersionsResponse, ListContactFlowModuleVersionsErrorBody]:
        """Retrieves a paginated list of all versions for a specific contact flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/versions"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListContactFlowModuleVersionsResponse],
            error_mapper=list_contact_flow_module_versions_error_mapper,
            request_options=request_options,
        )

    def list_contact_flow_versions(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContactFlowVersionsResponse, ListContactFlowVersionsErrorBody]:
        """Returns all the available versions for the specified Connect Customer instance and flow identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/versions"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactFlowId", contact_flow_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListContactFlowVersionsResponse],
            error_mapper=list_contact_flow_versions_error_mapper,
            request_options=request_options,
        )

    def list_evaluation_form_versions(
        self,
        instance_id: str,
        evaluation_form_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEvaluationFormVersionsResponse, ListEvaluationFormVersionsErrorBody]:
        """Lists versions of an evaluation form in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_form_id: The unique identifier for the evaluation form.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/evaluation-forms/{InstanceId}/{EvaluationFormId}/versions"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EvaluationFormId", evaluation_form_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEvaluationFormVersionsResponse],
            error_mapper=list_evaluation_form_versions_error_mapper,
            request_options=request_options,
        )

    def list_view_versions(
        self,
        instance_id: str,
        view_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListViewVersionsResponse, ListViewVersionsErrorBody]:
        """Returns all the available versions for the specified Connect Customer instance and view identifier. Results
        will be sorted from highest to lowest.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/views/{InstanceId}/{ViewId}/versions"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ViewId", view_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListViewVersionsResponse],
            error_mapper=list_view_versions_error_mapper,
            request_options=request_options,
        )


class AsyncVersionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_contact_flow_module_version(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        body: ContactFlowModulesVersionRequest | ContactFlowModulesVersionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateContactFlowModuleVersionResponse, CreateContactFlowModuleVersionErrorBody]:
        """Creates an immutable snapshot of a contact flow module, preserving its content and settings at a specific
        point in time for version control and rollback capabilities.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/version"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowModulesVersionRequest | ContactFlowModulesVersionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateContactFlowModuleVersionResponse],
            error_mapper=create_contact_flow_module_version_error_mapper,
            request_options=request_options,
        )

    async def create_contact_flow_version(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsVersionRequest | ContactFlowsVersionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateContactFlowVersionResponse, CreateContactFlowVersionErrorBody]:
        """Publishes a new version of the flow provided. Versions are immutable and monotonically increasing. If the
        FlowContentSha256 provided is different from the FlowContentSha256 of the $LATEST published flow content, then
        an error is returned.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/version"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactFlowId", contact_flow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowsVersionRequest | ContactFlowsVersionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateContactFlowVersionResponse],
            error_mapper=create_contact_flow_version_error_mapper,
            request_options=request_options,
        )

    async def create_view_version(
        self,
        instance_id: str,
        view_id: str,
        *,
        body: ViewsVersionsRequest | ViewsVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateViewVersionResponse, CreateViewVersionErrorBody]:
        """Publishes a new version of the view identifier. Versions are immutable and monotonically increasing. It
        returns the highest version if there is no change in content compared to that version. An error is displayed if
        the supplied ViewContentSha256 is different from the ViewContentSha256 of the $LATEST alias.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/views/{InstanceId}/{ViewId}/versions"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ViewId", view_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ViewsVersionsRequest | ViewsVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateViewVersionResponse],
            error_mapper=create_view_version_error_mapper,
            request_options=request_options,
        )

    async def delete_contact_flow_module_version(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        contact_flow_module_version: int,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteContactFlowModuleVersionErrorBody]:
        """Removes a specific version of a contact flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            contact_flow_module_version: The version of the flow module to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/version/{ContactFlowModuleVersion}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
                param[int]("ContactFlowModuleVersion", contact_flow_module_version),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_contact_flow_module_version_error_mapper,
            request_options=request_options,
        )

    async def delete_contact_flow_version(
        self,
        instance_id: str,
        contact_flow_id: str,
        contact_flow_version: int,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteContactFlowVersionErrorBody]:
        """Deletes the particular version specified in flow version identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            contact_flow_version: The identifier of the flow version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/contact-flows/{InstanceId}/{ContactFlowId}/version/{ContactFlowVersion}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowId", contact_flow_id),
                param[int]("ContactFlowVersion", contact_flow_version),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_contact_flow_version_error_mapper,
            request_options=request_options,
        )

    async def delete_view_version(
        self,
        instance_id: str,
        view_id: str,
        view_version: int,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteViewVersionErrorBody]:
        """Deletes the particular version specified in ViewVersion identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            view_version: The version number of the view.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/views/{InstanceId}/{ViewId}/versions/{ViewVersion}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ViewId", view_id),
                param[int]("ViewVersion", view_version),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_view_version_error_mapper,
            request_options=request_options,
        )

    async def list_contact_flow_module_versions(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContactFlowModuleVersionsResponse, ListContactFlowModuleVersionsErrorBody]:
        """Retrieves a paginated list of all versions for a specific contact flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/versions"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListContactFlowModuleVersionsResponse],
            error_mapper=list_contact_flow_module_versions_error_mapper,
            request_options=request_options,
        )

    async def list_contact_flow_versions(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContactFlowVersionsResponse, ListContactFlowVersionsErrorBody]:
        """Returns all the available versions for the specified Connect Customer instance and flow identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/versions"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactFlowId", contact_flow_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListContactFlowVersionsResponse],
            error_mapper=list_contact_flow_versions_error_mapper,
            request_options=request_options,
        )

    async def list_evaluation_form_versions(
        self,
        instance_id: str,
        evaluation_form_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEvaluationFormVersionsResponse, ListEvaluationFormVersionsErrorBody]:
        """Lists versions of an evaluation form in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_form_id: The unique identifier for the evaluation form.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/evaluation-forms/{InstanceId}/{EvaluationFormId}/versions"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EvaluationFormId", evaluation_form_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEvaluationFormVersionsResponse],
            error_mapper=list_evaluation_form_versions_error_mapper,
            request_options=request_options,
        )

    async def list_view_versions(
        self,
        instance_id: str,
        view_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListViewVersionsResponse, ListViewVersionsErrorBody]:
        """Returns all the available versions for the specified Connect Customer instance and view identifier. Results
        will be sorted from highest to lowest.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/views/{InstanceId}/{ViewId}/versions"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ViewId", view_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListViewVersionsResponse],
            error_mapper=list_view_versions_error_mapper,
            request_options=request_options,
        )
