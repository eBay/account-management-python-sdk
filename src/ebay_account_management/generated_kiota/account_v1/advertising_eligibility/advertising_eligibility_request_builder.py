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
    from ..models.seller_eligibility_multi_program_response import SellerEligibilityMultiProgramResponse

class Advertising_eligibilityRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /advertising_eligibility
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Advertising_eligibilityRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/advertising_eligibility{?program_types*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[Advertising_eligibilityRequestBuilderGetQueryParameters]] = None) -> Optional[SellerEligibilityMultiProgramResponse]:
        """
        This method allows developers to check the seller eligibility status for eBay advertising programs.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[SellerEligibilityMultiProgramResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ..models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "401": Error,
            "403": Error,
            "429": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.seller_eligibility_multi_program_response import SellerEligibilityMultiProgramResponse

        return await self.request_adapter.send_async(request_info, SellerEligibilityMultiProgramResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[Advertising_eligibilityRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        This method allows developers to check the seller eligibility status for eBay advertising programs.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> Advertising_eligibilityRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Advertising_eligibilityRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Advertising_eligibilityRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class Advertising_eligibilityRequestBuilderGetQueryParameters():
        """
        This method allows developers to check the seller eligibility status for eBay advertising programs.
        """
        # A comma-separated list of eBay advertising programs for which eligibility status will be returned.<br><br> See the <a href="/develop/api/sell/account_api_v1#sell-account_api_v1-advertising_eligibility-getadvertisingeligibility.advertisingprogramenum" target="_blank">AdvertisingProgramEnum</a> type for a list of supported values.<br><br>If no programs are specified, the results will be returned for all programs.
        program_types: Optional[str] = None

    
    @dataclass
    class Advertising_eligibilityRequestBuilderGetRequestConfiguration(RequestConfiguration[Advertising_eligibilityRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

