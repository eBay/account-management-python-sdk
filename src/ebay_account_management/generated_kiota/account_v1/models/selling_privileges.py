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
    from .selling_limit import SellingLimit

@dataclass
class SellingPrivileges(AdditionalDataHolder, Parsable):
    """
    This type is used by the base response of the <b>getPrivileges</b> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # If this field is returned as <code>true</code>, the seller's registration is completed. If this field is returned as <code>false</code>, the registration process is not complete.
    seller_registration_completed: Optional[bool] = None
    # This container lists the monthly cap for the quantity of items sold and total sales amount allowed for the seller's account. This container may not be returned if a seller does not have a monthly cap for total quantity sold and total sales amount. <p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>The selling limit value returned in <b>getPrivileges</b> may vary slightly from the value displayed in Seller Hub. The value in Seller Hub is an abbreviated figure, where rounding is applied.</span></p>
    selling_limit: Optional[SellingLimit] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SellingPrivileges:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SellingPrivileges
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SellingPrivileges()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .selling_limit import SellingLimit

        from .selling_limit import SellingLimit

        fields: dict[str, Callable[[Any], None]] = {
            "sellerRegistrationCompleted": lambda n : setattr(self, 'seller_registration_completed', n.get_bool_value()),
            "sellingLimit": lambda n : setattr(self, 'selling_limit', n.get_object_value(SellingLimit)),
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
        writer.write_bool_value("sellerRegistrationCompleted", self.seller_registration_completed)
        writer.write_object_value("sellingLimit", self.selling_limit)
        writer.write_additional_data_value(self.additional_data)
    

