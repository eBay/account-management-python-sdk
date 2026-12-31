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
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .item.with_jurisdiction_item_request_builder import WithJurisdictionItemRequestBuilder

class WithCountryCodeItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /sales_tax/{countryCode}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithCountryCodeItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/sales_tax/{countryCode}", path_parameters)
    
    def by_jurisdiction_id(self,jurisdiction_id: str) -> WithJurisdictionItemRequestBuilder:
        """
        Gets an item from the ebay_account_management.generated_kiota.account_v1.sales_tax.item.item collection
        param jurisdiction_id: This path parameter specifies the ID of the sales tax jurisdiction for the tax table entry to be retrieved.<br><br>Valid jurisdiction IDs can be retrieved using the <a href="/develop/api/sell/metadata_api#sell-metadata_api-country-getsalestaxjurisdictions" target="_blank ">getSalesTaxJurisdiction</a> method of the Metadata API.<br><br><span class="tablenote"><b>Note:</b> When <code>countryCode</code> is set to <code>US</code>, the only supported values for <code>jurisdictionId</code> are:<ul><li><code>AS</code> (American Samoa)</li><li><code>GU</code> (Guam)</li><li><code>MP</code> (Northern Mariana Islands)</li><li><code>PW</code> (Palau)</li><li><code>VI</code> (US Virgin Islands)</li></ul></span>
        Returns: WithJurisdictionItemRequestBuilder
        """
        if jurisdiction_id is None:
            raise TypeError("jurisdiction_id cannot be null.")
        from .item.with_jurisdiction_item_request_builder import WithJurisdictionItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["jurisdictionId"] = jurisdiction_id
        return WithJurisdictionItemRequestBuilder(self.request_adapter, url_tpl_params)
    

