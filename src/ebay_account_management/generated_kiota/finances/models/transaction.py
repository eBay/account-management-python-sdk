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
    from .booking_entry_enum import BookingEntryEnum
    from .buyer import Buyer
    from .fee_jurisdiction import FeeJurisdiction
    from .fee_type_enum import FeeTypeEnum
    from .order_line_item import OrderLineItem
    from .payout_details import PayoutDetails
    from .reference import Reference
    from .tax import Tax
    from .transaction_status_enum import TransactionStatusEnum
    from .transaction_type_enum import TransactionTypeEnum

@dataclass
class Transaction(AdditionalDataHolder, Parsable):
    """
    This type is used to express the details of one of the following monetary transactions: a buyer's payment for an order, a refund to the buyer for a returned item or cancelled order, or a credit issued by eBay to the seller's account.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container shows the dollar value and currency type of the monetary transaction. This field is always returned even when eBay has yet to initiate a payout for the order.
    amount: Optional[Amount] = None
    # The enumeration value returned in this field indicates if the monetary transaction amount is a (<code>CREDIT</code>) or a (<code>DEBIT</code>) to the seller's account.
    booking_entry: Optional[BookingEntryEnum] = None
    # This is the unique eBay user ID for the buyer who purchased the order. This field is not returned for <code>TRANSFER</code> monetary transaction types.
    buyer: Optional[Buyer] = None
    # This is the amount of sales tax that has been collected by eBay for an order.<br><br><span class="tablenote"><b>Note:</b> Sales tax applies only to <code>SALE</code> and <code>REFUND</code> transactions (<b>transactionType</b>).</span>
    e_bay_collected_tax_amount: Optional[Amount] = None
    # This container stores information about region-specific fees that are charged to sellers.
    fee_jurisdiction: Optional[FeeJurisdiction] = None
    # The enumeration value returned in this field indicates the type of fee that was deducted from the seller payout.
    fee_type: Optional[FeeTypeEnum] = None
    # The unique identifier of the eBay order associated with the monetary transaction.
    order_id: Optional[str] = None
    # This array either shows the order line item transactional fees related to a <code>SALE</code> transaction and deducted from the payout associated with that order, or it shows the transactional fee credits going back to the seller in the case of a <code>REFUND</code> transaction.
    order_line_items: Optional[list[OrderLineItem]] = None
    # This string value indicates the entity that is processing the payment.
    payments_entity: Optional[str] = None
    # This container provides the payout details for a split-payout case. This container is only returned for split-payout use cases.
    payout_details: Optional[PayoutDetails] = None
    # The unique identifier of the seller payout associated with the monetary transaction.
    payout_id: Optional[str] = None
    # This field contains reference information for the transaction fee. This includes an ID and the type of ID provided (such as item ID).
    references: Optional[list[Reference]] = None
    # The Sales Record Number associated with a sales order. Sales Record Numbers are Selling Manager/Selling Manager Pro identifiers that are created at order checkout.<br><br><span class="tablenote"><strong>Note:</strong> For all orders originating after February 1, 2020, a value of <code>0</code> will be returned in this field. The Sales Record Number field has also been removed from Seller Hub. Instead of <strong>salesRecordReference</strong>, depend on <strong>orderId</strong> instead as the identifier of the order. The <strong>salesRecordReference</strong> field has been scheduled for deprecation, and a date for when this field will no longer be returned at all will be announced soon.</span>
    sales_record_reference: Optional[str] = None
    # This array shows the tax type and amount applicable to the transaction. <br><br><span class="tablenote"><b>Note:</b> Currently, this array is only returned for tax charged against a purchased eBay shipping label.</span>
    taxes: Optional[list[Tax]] = None
    # This amount is the total amount of selling fees paid for order.
    total_fee_amount: Optional[Amount] = None
    # This amount is the total amount for the order before selling fees are deducted from the seller payout associated with the order.
    total_fee_basis_amount: Optional[Amount] = None
    # This timestamp indicates when the monetary transaction (order purchase, buyer refund, seller credit) occurred. The following (UTC) format is used: <code>YYYY-MM-DDTHH:MM:SS.SSSZ</code>. For example, <code>2015-08-04T19:09:02.768Z</code>.
    transaction_date: Optional[str] = None
    # Sales tax collected by eBay, applicable only for SALE and REFUND.
    transaction_ebay_collected_tax_amount: Optional[Amount] = None
    # This field, when combined with the <a href="#response.transactions.transactionType" >transactionType</a> field, provides a unique identifier of the monetary transaction.
    transaction_id: Optional[str] = None
    # This field applies to shipping label transactions, sales transactions where payout is on hold, and non-sale charge fees.
    transaction_memo: Optional[str] = None
    # This enumeration value indicates the current status of the seller payout associated with the monetary transaction.
    transaction_status: Optional[TransactionStatusEnum] = None
    # This enumeration value indicates the type of monetary transaction.
    transaction_type: Optional[TransactionTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Transaction:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Transaction
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Transaction()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .booking_entry_enum import BookingEntryEnum
        from .buyer import Buyer
        from .fee_jurisdiction import FeeJurisdiction
        from .fee_type_enum import FeeTypeEnum
        from .order_line_item import OrderLineItem
        from .payout_details import PayoutDetails
        from .reference import Reference
        from .tax import Tax
        from .transaction_status_enum import TransactionStatusEnum
        from .transaction_type_enum import TransactionTypeEnum

        from .amount import Amount
        from .booking_entry_enum import BookingEntryEnum
        from .buyer import Buyer
        from .fee_jurisdiction import FeeJurisdiction
        from .fee_type_enum import FeeTypeEnum
        from .order_line_item import OrderLineItem
        from .payout_details import PayoutDetails
        from .reference import Reference
        from .tax import Tax
        from .transaction_status_enum import TransactionStatusEnum
        from .transaction_type_enum import TransactionTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "amount": lambda n : setattr(self, 'amount', n.get_object_value(Amount)),
            "bookingEntry": lambda n : setattr(self, 'booking_entry', n.get_enum_value(BookingEntryEnum)),
            "buyer": lambda n : setattr(self, 'buyer', n.get_object_value(Buyer)),
            "eBayCollectedTaxAmount": lambda n : setattr(self, 'e_bay_collected_tax_amount', n.get_object_value(Amount)),
            "feeJurisdiction": lambda n : setattr(self, 'fee_jurisdiction', n.get_object_value(FeeJurisdiction)),
            "feeType": lambda n : setattr(self, 'fee_type', n.get_enum_value(FeeTypeEnum)),
            "orderId": lambda n : setattr(self, 'order_id', n.get_str_value()),
            "orderLineItems": lambda n : setattr(self, 'order_line_items', n.get_collection_of_object_values(OrderLineItem)),
            "paymentsEntity": lambda n : setattr(self, 'payments_entity', n.get_str_value()),
            "payoutDetails": lambda n : setattr(self, 'payout_details', n.get_object_value(PayoutDetails)),
            "payoutId": lambda n : setattr(self, 'payout_id', n.get_str_value()),
            "references": lambda n : setattr(self, 'references', n.get_collection_of_object_values(Reference)),
            "salesRecordReference": lambda n : setattr(self, 'sales_record_reference', n.get_str_value()),
            "taxes": lambda n : setattr(self, 'taxes', n.get_collection_of_object_values(Tax)),
            "totalFeeAmount": lambda n : setattr(self, 'total_fee_amount', n.get_object_value(Amount)),
            "totalFeeBasisAmount": lambda n : setattr(self, 'total_fee_basis_amount', n.get_object_value(Amount)),
            "transactionDate": lambda n : setattr(self, 'transaction_date', n.get_str_value()),
            "ebayCollectedTaxAmount": lambda n : setattr(self, 'transaction_ebay_collected_tax_amount', n.get_object_value(Amount)),
            "transactionId": lambda n : setattr(self, 'transaction_id', n.get_str_value()),
            "transactionMemo": lambda n : setattr(self, 'transaction_memo', n.get_str_value()),
            "transactionStatus": lambda n : setattr(self, 'transaction_status', n.get_enum_value(TransactionStatusEnum)),
            "transactionType": lambda n : setattr(self, 'transaction_type', n.get_enum_value(TransactionTypeEnum)),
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
        writer.write_enum_value("bookingEntry", self.booking_entry)
        writer.write_object_value("buyer", self.buyer)
        writer.write_object_value("eBayCollectedTaxAmount", self.e_bay_collected_tax_amount)
        writer.write_object_value("feeJurisdiction", self.fee_jurisdiction)
        writer.write_enum_value("feeType", self.fee_type)
        writer.write_str_value("orderId", self.order_id)
        writer.write_collection_of_object_values("orderLineItems", self.order_line_items)
        writer.write_str_value("paymentsEntity", self.payments_entity)
        writer.write_object_value("payoutDetails", self.payout_details)
        writer.write_str_value("payoutId", self.payout_id)
        writer.write_collection_of_object_values("references", self.references)
        writer.write_str_value("salesRecordReference", self.sales_record_reference)
        writer.write_collection_of_object_values("taxes", self.taxes)
        writer.write_object_value("totalFeeAmount", self.total_fee_amount)
        writer.write_object_value("totalFeeBasisAmount", self.total_fee_basis_amount)
        writer.write_str_value("transactionDate", self.transaction_date)
        writer.write_object_value("ebayCollectedTaxAmount", self.transaction_ebay_collected_tax_amount)
        writer.write_str_value("transactionId", self.transaction_id)
        writer.write_str_value("transactionMemo", self.transaction_memo)
        writer.write_enum_value("transactionStatus", self.transaction_status)
        writer.write_enum_value("transactionType", self.transaction_type)
        writer.write_additional_data_value(self.additional_data)
    

