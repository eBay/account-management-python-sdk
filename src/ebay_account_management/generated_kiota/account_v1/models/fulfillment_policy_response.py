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
    from .fulfillment_policy import FulfillmentPolicy

@dataclass
class FulfillmentPolicyResponse(AdditionalDataHolder, Parsable):
    """
    The response payload for the <b>getFulfillmentPolicies</b> method.<br><br><span class="tablenote"><b>Note</b>: Pagination has not yet been enabled for <b>getFulfillmentPolicies</b>, so all of the pagination-related fields are for future use.</span>
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A list of all of the seller's fulfillment policies defined for the specified marketplace. This array will be returned as empty if no fulfillment policies are defined for the specified marketplace.
    fulfillment_policies: Optional[list[FulfillmentPolicy]] = None
    # This field is for future use.
    href: Optional[str] = None
    # This field is for future use.
    limit: Optional[int] = None
    # This field is for future use.
    next: Optional[str] = None
    # This field is for future use.
    offset: Optional[int] = None
    # This field is for future use.
    prev: Optional[str] = None
    # The total number of fulfillment policies retrieved in the result set.  <br><br>If no fulfillment policies are defined for the specified marketplace, this field is returned with a value of <code>0</code>.
    total: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> FulfillmentPolicyResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: FulfillmentPolicyResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return FulfillmentPolicyResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .fulfillment_policy import FulfillmentPolicy

        from .fulfillment_policy import FulfillmentPolicy

        fields: dict[str, Callable[[Any], None]] = {
            "fulfillmentPolicies": lambda n : setattr(self, 'fulfillment_policies', n.get_collection_of_object_values(FulfillmentPolicy)),
            "href": lambda n : setattr(self, 'href', n.get_str_value()),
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
        writer.write_collection_of_object_values("fulfillmentPolicies", self.fulfillment_policies)
        writer.write_str_value("href", self.href)
        writer.write_int_value("limit", self.limit)
        writer.write_str_value("next", self.next)
        writer.write_int_value("offset", self.offset)
        writer.write_str_value("prev", self.prev)
        writer.write_int_value("total", self.total)
        writer.write_additional_data_value(self.additional_data)
    

