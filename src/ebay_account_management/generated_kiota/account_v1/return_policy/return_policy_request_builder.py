# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from ..models.error import Error
    from ..models.return_policy_request import ReturnPolicyRequest
    from ..models.return_policy_response import ReturnPolicyResponse
    from ..models.set_return_policy_response import SetReturnPolicyResponse
    from .get_by_policy_name.get_by_policy_name_request_builder import Get_by_policy_nameRequestBuilder
    from .item.with_return_policy_item_request_builder import WithReturn_policy_ItemRequestBuilder

class Return_policyRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /return_policy
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Return_policyRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/return_policy", path_parameters)
    
    def by_return_policy_id(self,return_policy_id: str) -> WithReturn_policy_ItemRequestBuilder:
        """
        Gets an item from the ebay_account_management.generated_kiota.account_v1.return_policy.item collection
        param return_policy_id: This path parameter specifies the unique identifier of the return policy you want to retrieve. <br><br> This ID can be retrieved for a return policy by using the <a href="/develop/api/sell/account_api_v1#sell-account_api_v1-return_policy-getreturnpolicies" target="_blank ">getReturnPolicies</a> method.
        Returns: WithReturn_policy_ItemRequestBuilder
        """
        if return_policy_id is None:
            raise TypeError("return_policy_id cannot be null.")
        from .item.with_return_policy_item_request_builder import WithReturn_policy_ItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["return_policy_id"] = return_policy_id
        return WithReturn_policy_ItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[Return_policyRequestBuilderGetQueryParameters]] = None) -> Optional[ReturnPolicyResponse]:
        """
        This method retrieves all the return policies configured for the marketplace you specify using the <code>marketplace_id</code> query parameter.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[ReturnPolicyResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ..models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.return_policy_response import ReturnPolicyResponse

        return await self.request_adapter.send_async(request_info, ReturnPolicyResponse, error_mapping)
    
    async def post(self,body: ReturnPolicyRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[SetReturnPolicyResponse]:
        """
        This method creates a new return policy where the policy encapsulates seller's terms for returning items.  <br><br>Each policy targets a specific marketplace, and you can create multiple policies for each marketplace. Return policies are not applicable to motor-vehicle listings.<br><br>A successful request returns the <b>getReturnPolicy</b> URI to the new policy in the <b>Location</b> response header and the ID for the new policy is returned in the response payload.  <p class="tablenote"><b>Tip:</b> For details on creating and using the business policies supported by the Account API, see <a href="/api-docs/sell/static/seller-accounts/business-policies.html">eBay business policies</a>.</p>
        param body: This root container defines a seller's return business policy for a specific marketplace and category group. This type is used when creating or updating a return business policy.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[SetReturnPolicyResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ..models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.set_return_policy_response import SetReturnPolicyResponse

        return await self.request_adapter.send_async(request_info, SetReturnPolicyResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[Return_policyRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        This method retrieves all the return policies configured for the marketplace you specify using the <code>marketplace_id</code> query parameter.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, '{+baseurl}/return_policy?marketplace_id={marketplace_id}', self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: ReturnPolicyRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method creates a new return policy where the policy encapsulates seller's terms for returning items.  <br><br>Each policy targets a specific marketplace, and you can create multiple policies for each marketplace. Return policies are not applicable to motor-vehicle listings.<br><br>A successful request returns the <b>getReturnPolicy</b> URI to the new policy in the <b>Location</b> response header and the ID for the new policy is returned in the response payload.  <p class="tablenote"><b>Tip:</b> For details on creating and using the business policies supported by the Account API, see <a href="/api-docs/sell/static/seller-accounts/business-policies.html">eBay business policies</a>.</p>
        param body: This root container defines a seller's return business policy for a specific marketplace and category group. This type is used when creating or updating a return business policy.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> Return_policyRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Return_policyRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Return_policyRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def get_by_policy_name(self) -> Get_by_policy_nameRequestBuilder:
        """
        The get_by_policy_name property
        """
        from .get_by_policy_name.get_by_policy_name_request_builder import Get_by_policy_nameRequestBuilder

        return Get_by_policy_nameRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class Return_policyRequestBuilderGetQueryParameters():
        """
        This method retrieves all the return policies configured for the marketplace you specify using the <code>marketplace_id</code> query parameter.
        """
        # This query parameter specifies the ID of the eBay marketplace of the policies you want to retrieve. For implementation help, refer to eBay API documentation at https://developer.ebay.com/develop/api/sell/account_api_v1#sell-account_api_v1-payment_policy-getpaymentpolicies.marketplaceidenum
        marketplace_id: Optional[str] = None

    
    @dataclass
    class Return_policyRequestBuilderGetRequestConfiguration(RequestConfiguration[Return_policyRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class Return_policyRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

