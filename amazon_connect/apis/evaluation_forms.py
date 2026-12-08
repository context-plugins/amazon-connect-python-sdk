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
from ..errors.create_evaluation_form_error import CreateEvaluationFormErrorBody, create_evaluation_form_error_mapper
from ..errors.delete_evaluation_form_error import DeleteEvaluationFormErrorBody, delete_evaluation_form_error_mapper
from ..errors.describe_evaluation_form_error import (
    DescribeEvaluationFormErrorBody,
    describe_evaluation_form_error_mapper,
)
from ..errors.list_evaluation_forms_error import ListEvaluationFormsErrorBody, list_evaluation_forms_error_mapper
from ..errors.update_evaluation_form_error import UpdateEvaluationFormErrorBody, update_evaluation_form_error_mapper
from ..models.create_evaluation_form_response import CreateEvaluationFormResponse
from ..models.describe_evaluation_form_response import DescribeEvaluationFormResponse
from ..models.evaluation_forms_request import EvaluationFormsRequest, EvaluationFormsRequestDict
from ..models.evaluation_forms_request_update_evaluation_form import (
    EvaluationFormsRequestUpdateEvaluationForm,
    EvaluationFormsRequestUpdateEvaluationFormDict,
)
from ..models.list_evaluation_forms_response import ListEvaluationFormsResponse
from ..models.update_evaluation_form_response import UpdateEvaluationFormResponse
from ..server.server import Server


class EvaluationForms:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EvaluationFormsWithRawResponse(client, server, auth)

    def create_evaluation_form(
        self,
        instance_id: str,
        *,
        body: EvaluationFormsRequest | EvaluationFormsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateEvaluationFormResponse:
        """Creates an evaluation form in the specified Connect Customer instance. The form can be used to define
        questions related to agent performance, and create sections to organize such questions. Question and section
        identifiers cannot be duplicated within the same evaluation form.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceConflictException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | ResourceNotFoundException |
                ResourceConflictException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_evaluation_form(instance_id, body=body, request_options=request_options)
        )

    def delete_evaluation_form(
        self,
        instance_id: str,
        evaluation_form_id: str,
        *,
        version: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes an evaluation form in the specified Connect Customer instance. If the version property is provided,
        only the specified version of the evaluation form is deleted. If no version is provided, then the full form (all
        versions) is deleted.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_form_id: The unique identifier for the evaluation form.
            version: The unique identifier for the evaluation form.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceConflictException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ResourceConflictException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_evaluation_form(
                instance_id, evaluation_form_id, version=version, request_options=request_options
            ),
        )

    def describe_evaluation_form(
        self,
        instance_id: str,
        evaluation_form_id: str,
        *,
        version: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeEvaluationFormResponse:
        """Describes an evaluation form in the specified Connect Customer instance. If the version property is not
        provided, the latest version of the evaluation form is described.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_form_id: A unique identifier for the contact evaluation.
            version: A version of the evaluation form.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_evaluation_form(
                instance_id, evaluation_form_id, version=version, request_options=request_options
            ),
        )

    def list_evaluation_forms(
        self,
        instance_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEvaluationFormsResponse:
        """Lists evaluation forms in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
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
            self._with_raw_response.list_evaluation_forms(
                instance_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_evaluation_form(
        self,
        instance_id: str,
        evaluation_form_id: str,
        *,
        body: EvaluationFormsRequestUpdateEvaluationForm | EvaluationFormsRequestUpdateEvaluationFormDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateEvaluationFormResponse:
        """Updates details about a specific evaluation form version in the specified Connect Customer instance. Question
        and section identifiers cannot be duplicated within the same evaluation form. This operation does not support
        partial updates. Instead it does a full update of evaluation form content.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_form_id: The unique identifier for the evaluation form.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceConflictException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | ResourceNotFoundException |
                ResourceConflictException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_evaluation_form(
                instance_id, evaluation_form_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> EvaluationFormsWithRawResponse:
        return self._with_raw_response


class AsyncEvaluationForms:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEvaluationFormsWithRawResponse(client, server, auth)

    async def create_evaluation_form(
        self,
        instance_id: str,
        *,
        body: EvaluationFormsRequest | EvaluationFormsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateEvaluationFormResponse:
        """Creates an evaluation form in the specified Connect Customer instance. The form can be used to define
        questions related to agent performance, and create sections to organize such questions. Question and section
        identifiers cannot be duplicated within the same evaluation form.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceConflictException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | ResourceNotFoundException |
                ResourceConflictException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_evaluation_form(
                instance_id, body=body, request_options=request_options
            ),
        )

    async def delete_evaluation_form(
        self,
        instance_id: str,
        evaluation_form_id: str,
        *,
        version: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes an evaluation form in the specified Connect Customer instance. If the version property is provided,
        only the specified version of the evaluation form is deleted. If no version is provided, then the full form (all
        versions) is deleted.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_form_id: The unique identifier for the evaluation form.
            version: The unique identifier for the evaluation form.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceConflictException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ResourceConflictException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_evaluation_form(
                instance_id, evaluation_form_id, version=version, request_options=request_options
            ),
        )

    async def describe_evaluation_form(
        self,
        instance_id: str,
        evaluation_form_id: str,
        *,
        version: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeEvaluationFormResponse:
        """Describes an evaluation form in the specified Connect Customer instance. If the version property is not
        provided, the latest version of the evaluation form is described.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_form_id: A unique identifier for the contact evaluation.
            version: A version of the evaluation form.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_evaluation_form(
                instance_id, evaluation_form_id, version=version, request_options=request_options
            ),
        )

    async def list_evaluation_forms(
        self,
        instance_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEvaluationFormsResponse:
        """Lists evaluation forms in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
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
            await self._with_raw_response.list_evaluation_forms(
                instance_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_evaluation_form(
        self,
        instance_id: str,
        evaluation_form_id: str,
        *,
        body: EvaluationFormsRequestUpdateEvaluationForm | EvaluationFormsRequestUpdateEvaluationFormDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateEvaluationFormResponse:
        """Updates details about a specific evaluation form version in the specified Connect Customer instance. Question
        and section identifiers cannot be duplicated within the same evaluation form. This operation does not support
        partial updates. Instead it does a full update of evaluation form content.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_form_id: The unique identifier for the evaluation form.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceConflictException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | ResourceNotFoundException |
                ResourceConflictException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_evaluation_form(
                instance_id, evaluation_form_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEvaluationFormsWithRawResponse:
        return self._with_raw_response


class EvaluationFormsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_evaluation_form(
        self,
        instance_id: str,
        *,
        body: EvaluationFormsRequest | EvaluationFormsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEvaluationFormResponse, CreateEvaluationFormErrorBody]:
        """Creates an evaluation form in the specified Connect Customer instance. The form can be used to define
        questions related to agent performance, and create sections to organize such questions. Question and section
        identifiers cannot be duplicated within the same evaluation form.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/evaluation-forms/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EvaluationFormsRequest | EvaluationFormsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateEvaluationFormResponse],
            error_mapper=create_evaluation_form_error_mapper,
            request_options=request_options,
        )

    def delete_evaluation_form(
        self,
        instance_id: str,
        evaluation_form_id: str,
        *,
        version: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteEvaluationFormErrorBody]:
        """Deletes an evaluation form in the specified Connect Customer instance. If the version property is provided,
        only the specified version of the evaluation form is deleted. If no version is provided, then the full form (all
        versions) is deleted.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_form_id: The unique identifier for the evaluation form.
            version: The unique identifier for the evaluation form.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/evaluation-forms/{InstanceId}/{EvaluationFormId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EvaluationFormId", evaluation_form_id)],
            query_params=[param[int | None]("version", version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_evaluation_form_error_mapper,
            request_options=request_options,
        )

    def describe_evaluation_form(
        self,
        instance_id: str,
        evaluation_form_id: str,
        *,
        version: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeEvaluationFormResponse, DescribeEvaluationFormErrorBody]:
        """Describes an evaluation form in the specified Connect Customer instance. If the version property is not
        provided, the latest version of the evaluation form is described.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_form_id: A unique identifier for the contact evaluation.
            version: A version of the evaluation form.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/evaluation-forms/{InstanceId}/{EvaluationFormId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EvaluationFormId", evaluation_form_id)],
            query_params=[param[int | None]("version", version)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeEvaluationFormResponse],
            error_mapper=describe_evaluation_form_error_mapper,
            request_options=request_options,
        )

    def list_evaluation_forms(
        self,
        instance_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEvaluationFormsResponse, ListEvaluationFormsErrorBody]:
        """Lists evaluation forms in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/evaluation-forms/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEvaluationFormsResponse],
            error_mapper=list_evaluation_forms_error_mapper,
            request_options=request_options,
        )

    def update_evaluation_form(
        self,
        instance_id: str,
        evaluation_form_id: str,
        *,
        body: EvaluationFormsRequestUpdateEvaluationForm | EvaluationFormsRequestUpdateEvaluationFormDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEvaluationFormResponse, UpdateEvaluationFormErrorBody]:
        """Updates details about a specific evaluation form version in the specified Connect Customer instance. Question
        and section identifiers cannot be duplicated within the same evaluation form. This operation does not support
        partial updates. Instead it does a full update of evaluation form content.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_form_id: The unique identifier for the evaluation form.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/evaluation-forms/{InstanceId}/{EvaluationFormId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EvaluationFormId", evaluation_form_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                EvaluationFormsRequestUpdateEvaluationForm | EvaluationFormsRequestUpdateEvaluationFormDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateEvaluationFormResponse],
            error_mapper=update_evaluation_form_error_mapper,
            request_options=request_options,
        )


class AsyncEvaluationFormsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_evaluation_form(
        self,
        instance_id: str,
        *,
        body: EvaluationFormsRequest | EvaluationFormsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEvaluationFormResponse, CreateEvaluationFormErrorBody]:
        """Creates an evaluation form in the specified Connect Customer instance. The form can be used to define
        questions related to agent performance, and create sections to organize such questions. Question and section
        identifiers cannot be duplicated within the same evaluation form.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/evaluation-forms/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EvaluationFormsRequest | EvaluationFormsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateEvaluationFormResponse],
            error_mapper=create_evaluation_form_error_mapper,
            request_options=request_options,
        )

    async def delete_evaluation_form(
        self,
        instance_id: str,
        evaluation_form_id: str,
        *,
        version: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteEvaluationFormErrorBody]:
        """Deletes an evaluation form in the specified Connect Customer instance. If the version property is provided,
        only the specified version of the evaluation form is deleted. If no version is provided, then the full form (all
        versions) is deleted.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_form_id: The unique identifier for the evaluation form.
            version: The unique identifier for the evaluation form.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/evaluation-forms/{InstanceId}/{EvaluationFormId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EvaluationFormId", evaluation_form_id)],
            query_params=[param[int | None]("version", version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_evaluation_form_error_mapper,
            request_options=request_options,
        )

    async def describe_evaluation_form(
        self,
        instance_id: str,
        evaluation_form_id: str,
        *,
        version: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeEvaluationFormResponse, DescribeEvaluationFormErrorBody]:
        """Describes an evaluation form in the specified Connect Customer instance. If the version property is not
        provided, the latest version of the evaluation form is described.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_form_id: A unique identifier for the contact evaluation.
            version: A version of the evaluation form.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/evaluation-forms/{InstanceId}/{EvaluationFormId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EvaluationFormId", evaluation_form_id)],
            query_params=[param[int | None]("version", version)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeEvaluationFormResponse],
            error_mapper=describe_evaluation_form_error_mapper,
            request_options=request_options,
        )

    async def list_evaluation_forms(
        self,
        instance_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEvaluationFormsResponse, ListEvaluationFormsErrorBody]:
        """Lists evaluation forms in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/evaluation-forms/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEvaluationFormsResponse],
            error_mapper=list_evaluation_forms_error_mapper,
            request_options=request_options,
        )

    async def update_evaluation_form(
        self,
        instance_id: str,
        evaluation_form_id: str,
        *,
        body: EvaluationFormsRequestUpdateEvaluationForm | EvaluationFormsRequestUpdateEvaluationFormDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEvaluationFormResponse, UpdateEvaluationFormErrorBody]:
        """Updates details about a specific evaluation form version in the specified Connect Customer instance. Question
        and section identifiers cannot be duplicated within the same evaluation form. This operation does not support
        partial updates. Instead it does a full update of evaluation form content.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_form_id: The unique identifier for the evaluation form.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/evaluation-forms/{InstanceId}/{EvaluationFormId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EvaluationFormId", evaluation_form_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                EvaluationFormsRequestUpdateEvaluationForm | EvaluationFormsRequestUpdateEvaluationFormDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateEvaluationFormResponse],
            error_mapper=update_evaluation_form_error_mapper,
            request_options=request_options,
        )
