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
    from .payout_instrument import PayoutInstrument
    from .payout_status_enum import PayoutStatusEnum

@dataclass
class Payout(AdditionalDataHolder, Parsable):
    """
    This type is used to express the details of one seller payout that is returned with the <strong>getPayout</strong> or <strong>getPayouts</strong> methods.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This is the total amount of the seller payout. The container shows the dollar amount of the payout and the currency used. The value of the payout is always shown, even if the payout has failed.
    amount: Optional[Amount] = None
    # This field contains additional information provided by the bank and passed on by the payment processor; e.g., the manner in which the transaction will appear on the seller's bank statement. The field is returned only when provided by the bank and processor.
    bank_reference: Optional[str] = None
    # This timestamp indicates the date/time when eBay last attempted to process a seller payout but it failed. This field is only returned if a seller payout fails, and the <strong>payoutStatus</strong> value shows <code>RETRYABLE_FAILED</code> or <code>TERMINAL_FAILED</code>. A seller can filter on the <b>lastAttemptedPayoutDate</b> in a <b>getPayouts</b> request.
    last_attempted_payout_date: Optional[str] = None
    # This timestamp indicates when the seller payout began processing. The following format is used: <code>YYYY-MM-DDTHH:MM:SS.SSSZ</code>. For example, <code>2015-08-04T19:09:02.768Z</code>. This field is still returned even if the payout was pending but failed (<strong>payoutStatus</strong> value shows <code>RETRYABLE_FAILED</code> or <code>TERMINAL_FAILED</code>).
    payout_date: Optional[str] = None
    # The unique identifier of the seller payout. This identifier is generated once eBay begins processing the payout to the seller's bank account.
    payout_id: Optional[str] = None
    # This container provides details about the seller's account that received (or is scheduled to receive) the payout. This container is still returned even if the payout failed.
    payout_instrument: Optional[PayoutInstrument] = None
    # This field contains information provided by upstream components, based on internal and external commitments. A typical message would contain the expected arrival time of the payout.
    payout_memo: Optional[str] = None
    # This field contains the unique identifier for the Payout Reference. In split-payout cases, this is the unique identifier reference (not true payout). This field is only returned and will show the associated true(actual) payout ID(s) when sellers in Mainland China enable split payouts between a Payoneer account and/or a bank account. <br><br><span class="tablenote"><b>Note: </b>Split-payout functionality will <b>only</b> be available to mainland China sellers.</span>
    payout_reference: Optional[str] = None
    # This enumeration value indicates the current status of the seller payout. For a successful payout, the value returned will be <code>SUCCEEDED</code>. See the <strong>PayoutStatusEnum</strong> type for more details on each payout status value.
    payout_status: Optional[PayoutStatusEnum] = None
    # This field provides more details about the current status of payout. The description returned here will correspond with enumeration value returned in the <strong>payoutStatus</strong> field. The following shows what description text might appear based on the different <strong>payoutStatus</strong> values:<ul><li><code>INITIATED</code>: <em>Preparing to send</em></li><li><code>SUCCEEDED</code>: <em>Funds sent</em></li><li><code>REVERSED</code>: <em>Waiting to retry : Money rejected by seller's bank</em></li><li><code>RETRYABLE_FAILED</code>: <em>Waiting to retry</em></li><li><code>TERMINAL_FAILED</code>: <em>Payout failed</em></li></ul>
    payout_status_description: Optional[str] = None
    # This container indicates the sum of a seller's net payout amount plus the <code>EXPRESS_PAYOUT_FEE</code> charged by eBay. The is expressed as a numeric value and the currency used.
    total_amount: Optional[Amount] = None
    # This container indicates the amount of the <code>EXPRESS_PAYOUT_FEE</code> charged by eBay when a seller requests payout to a debit card. The fee is expressed as a numeric value and the currency used.
    total_fee: Optional[Amount] = None
    # This array indicates all payout fees associated with a payout, including the fee type, amount, value, and currency.
    total_fee_details: Optional[list[Fee]] = None
    # This integer value indicates the number of monetary transactions (all orders, refunds, and credits, etc.) that have occurred with the corresponding payout. Its value should always be at least <code>1</code>, since there is at least one order per seller payout.<br/><br/>For split payouts, each of the two sibling payouts would be considered its own transaction. Because of this, if a seller had a payout for one order, but split the order between two accounts, the value would be <code>2</code> instead of <code>1</code>.<br><br><span class="tablenote"><b>Note: </b>Split-payout functionality is <b>only</b> applicable to mainland China sellers. </span>
    transaction_count: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Payout:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Payout
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Payout()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .fee import Fee
        from .payout_instrument import PayoutInstrument
        from .payout_status_enum import PayoutStatusEnum

        from .amount import Amount
        from .fee import Fee
        from .payout_instrument import PayoutInstrument
        from .payout_status_enum import PayoutStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "amount": lambda n : setattr(self, 'amount', n.get_object_value(Amount)),
            "bankReference": lambda n : setattr(self, 'bank_reference', n.get_str_value()),
            "lastAttemptedPayoutDate": lambda n : setattr(self, 'last_attempted_payout_date', n.get_str_value()),
            "payoutDate": lambda n : setattr(self, 'payout_date', n.get_str_value()),
            "payoutId": lambda n : setattr(self, 'payout_id', n.get_str_value()),
            "payoutInstrument": lambda n : setattr(self, 'payout_instrument', n.get_object_value(PayoutInstrument)),
            "payoutMemo": lambda n : setattr(self, 'payout_memo', n.get_str_value()),
            "payoutReference": lambda n : setattr(self, 'payout_reference', n.get_str_value()),
            "payoutStatus": lambda n : setattr(self, 'payout_status', n.get_enum_value(PayoutStatusEnum)),
            "payoutStatusDescription": lambda n : setattr(self, 'payout_status_description', n.get_str_value()),
            "totalAmount": lambda n : setattr(self, 'total_amount', n.get_object_value(Amount)),
            "totalFee": lambda n : setattr(self, 'total_fee', n.get_object_value(Amount)),
            "totalFeeDetails": lambda n : setattr(self, 'total_fee_details', n.get_collection_of_object_values(Fee)),
            "transactionCount": lambda n : setattr(self, 'transaction_count', n.get_int_value()),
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
        writer.write_object_value("amount", self.amount)
        writer.write_str_value("bankReference", self.bank_reference)
        writer.write_str_value("lastAttemptedPayoutDate", self.last_attempted_payout_date)
        writer.write_str_value("payoutDate", self.payout_date)
        writer.write_str_value("payoutId", self.payout_id)
        writer.write_object_value("payoutInstrument", self.payout_instrument)
        writer.write_str_value("payoutMemo", self.payout_memo)
        writer.write_str_value("payoutReference", self.payout_reference)
        writer.write_enum_value("payoutStatus", self.payout_status)
        writer.write_str_value("payoutStatusDescription", self.payout_status_description)
        writer.write_object_value("totalAmount", self.total_amount)
        writer.write_object_value("totalFee", self.total_fee)
        writer.write_collection_of_object_values("totalFeeDetails", self.total_fee_details)
        writer.write_int_value("transactionCount", self.transaction_count)
        writer.write_additional_data_value(self.additional_data)
    

