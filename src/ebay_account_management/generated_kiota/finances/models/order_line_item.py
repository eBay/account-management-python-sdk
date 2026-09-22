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
    from .amount import Amount
    from .fee import Fee

@dataclass
class OrderLineItem(AdditionalDataHolder, Parsable):
    """
    This type is used to show the fees and donations that are deducted from a seller payout for each line item in an order.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The list of donations applied to the line item.<br><br><span class="tablenote"><b>Note: </b>Currently, this array is only returned if the seller chooses to donate a percentage of the sales proceeds to a charitable organization registered with the eBay for Charity program.</span>
    donations: Optional[list[Fee]] = None
    # This amount is the order's total amount and equals what the buyer has paid. This value includes <b>transactions.amount</b>, <b>totalFeeAmount</b>, <b>eBayCollectedTaxAmount</b>, and shipping charges (if any).
    fee_basis_amount: Optional[Amount] = None
    # The unique identifier of an order line item.
    line_item_id: Optional[str] = None
    # An array of all fees accrued for the order line item and deducted from a seller payout.
    marketplace_fees: Optional[list[Fee]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OrderLineItem:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OrderLineItem
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OrderLineItem()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .fee import Fee

        from .amount import Amount
        from .fee import Fee

        fields: dict[str, Callable[[Any], None]] = {
            "donations": lambda n : setattr(self, 'donations', n.get_collection_of_object_values(Fee)),
            "feeBasisAmount": lambda n : setattr(self, 'fee_basis_amount', n.get_object_value(Amount)),
            "lineItemId": lambda n : setattr(self, 'line_item_id', n.get_str_value()),
            "marketplaceFees": lambda n : setattr(self, 'marketplace_fees', n.get_collection_of_object_values(Fee)),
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
        writer.write_collection_of_object_values("donations", self.donations)
        writer.write_object_value("feeBasisAmount", self.fee_basis_amount)
        writer.write_str_value("lineItemId", self.line_item_id)
        writer.write_collection_of_object_values("marketplaceFees", self.marketplace_fees)
        writer.write_additional_data_value(self.additional_data)
    

