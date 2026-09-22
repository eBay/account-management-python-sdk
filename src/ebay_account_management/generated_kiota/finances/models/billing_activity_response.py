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
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .billing_activity_line_item import BillingActivityLineItem

@dataclass
class BillingActivityResponse(AdditionalDataHolder, Parsable):
    """
    This type is the base response type used by the <b>getBillingActivities</b> method. 
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A list of billing activity entries that meet the filter criteria. Billing activity will include fees, credits, and promotional offers applied to the seller's account.
    billing_activities: Optional[list[BillingActivityLineItem]] = None
    # An integer representing the number of billing activity items returned in this response page.
    count: Optional[int] = None
    # The value of the <b>limit</b> parameter. This is the maximum number of line items, as filtered, of billing transactions to return per page from the result set.
    limit: Optional[int] = None
    # The URI for the next page of results starting with the resource name. This URI is returned if there is an additional page of results in the result set.
    next: Optional[str] = None
    # The value of the <b>offset</b> parameter. This field indicates how many results were skipped in the response. If an <b>offset</b> parameter was not included in the request, this value will default to <code>0</code>, returning the first page of results.
    offset: Optional[int] = None
    # The URI for the previous page of results starting with the resource name. This URI is returned if there is a previous page of results in the result set.
    prev: Optional[str] = None
    # The total number of billing transactions available that match the filter criteria. <p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>When the <b>total</b> value exceeds the <b>limit</b> value, there are multiple pages of results.</span></p>
    total: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BillingActivityResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BillingActivityResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BillingActivityResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .billing_activity_line_item import BillingActivityLineItem

        from .billing_activity_line_item import BillingActivityLineItem

        fields: dict[str, Callable[[Any], None]] = {
            "billingActivities": lambda n : setattr(self, 'billing_activities', n.get_collection_of_object_values(BillingActivityLineItem)),
            "count": lambda n : setattr(self, 'count', n.get_int_value()),
            "limit": lambda n : setattr(self, 'limit', n.get_int_value()),
            "next": lambda n : setattr(self, 'next', n.get_str_value()),
            "offset": lambda n : setattr(self, 'offset', n.get_int_value()),
            "prev": lambda n : setattr(self, 'prev', n.get_str_value()),
            "total": lambda n : setattr(self, 'total', n.get_int_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_collection_of_object_values("billingActivities", self.billing_activities)
        writer.write_int_value("count", self.count)
        writer.write_int_value("limit", self.limit)
        writer.write_str_value("next", self.next)
        writer.write_int_value("offset", self.offset)
        writer.write_str_value("prev", self.prev)
        writer.write_int_value("total", self.total)
        writer.write_additional_data_value(self.additional_data)
    

