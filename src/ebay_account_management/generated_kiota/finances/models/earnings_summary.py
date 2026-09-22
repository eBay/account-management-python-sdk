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
    from .expense import Expense

@dataclass
class EarningsSummary(AdditionalDataHolder, Parsable):
    """
    This type defines a summarized view of earnings information derived from one order. It defines fields that provides a summarized view of earnings information derived from one order including aggregated financial values for gross amount, expenses, earnings, and refunds. 
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container provides the total expenses associated with an order, including:<br><ul><li>Fees and fee credits (transaction fees, other fees, and ad fees)</li><li>Shipping labels</li><li>Donations</li></ul>It is used by both the <b>getOrderEarnings</b> and <b>getOrderEarningsById</b> methods. <p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Expenses are always in the seller's payout currency. Conversion-related fields (such as <b>exchangeRate</b> or converted from/to fields) in this container do not apply to the <b>order_earnings</b> resource.</span></p>
    expenses: Optional[Expense] = None
    # This container shows the gross amount before any eBay deductions. This amount includes the item subtotal, buyer-paid shipping and handling, and seller-collected tax paid by the buyer. <br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>This amount does not include any taxes or fees that eBay collects from the buyer.</span></p><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Gross amount is always in the seller's payout currency. Conversion-related fields (such as <b>exchangeRate</b> or converted from/to fields) in this container do not apply to the <b>order_earnings</b> resource.</span></p>
    gross_amount: Optional[Amount] = None
    # This container shows your earnings after deducting expenses and any refunds from your gross amount.<p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Order earnings are always in the seller's payout currency. Conversion-related fields (such as <b>exchangeRate</b> or converted from/to fields) in this container do not apply to the <b>order_earnings</b> resource.</span></p>
    order_earnings: Optional[Amount] = None
    # This container includes refunds for returns, cases, cancellations, requests, and disputes. It does not include fee credits.<br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Refunds are always in the seller's payout currency. Conversion-related fields (such as <b>exchangeRate</b> or converted from/to fields) in this container do not apply to the <b>order_earnings</b> resource.</span></p>
    refunds: Optional[Amount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> EarningsSummary:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: EarningsSummary
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return EarningsSummary()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .expense import Expense

        from .amount import Amount
        from .expense import Expense

        fields: dict[str, Callable[[Any], None]] = {
            "expenses": lambda n : setattr(self, 'expenses', n.get_object_value(Expense)),
            "grossAmount": lambda n : setattr(self, 'gross_amount', n.get_object_value(Amount)),
            "orderEarnings": lambda n : setattr(self, 'order_earnings', n.get_object_value(Amount)),
            "refunds": lambda n : setattr(self, 'refunds', n.get_object_value(Amount)),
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
        writer.write_object_value("expenses", self.expenses)
        writer.write_object_value("grossAmount", self.gross_amount)
        writer.write_object_value("orderEarnings", self.order_earnings)
        writer.write_object_value("refunds", self.refunds)
        writer.write_additional_data_value(self.additional_data)
    

