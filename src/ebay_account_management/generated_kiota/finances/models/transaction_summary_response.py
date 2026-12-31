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

@dataclass
class TransactionSummaryResponse(AdditionalDataHolder, Parsable):
    """
    This type is the base response type of the <strong>getTransactionSummary</strong> method, and based on the filters that are used in the <strong>getTransactionSummary</strong> call URI, the response may include total count and amount of the seller's sales and credits, total count and amount of buyer refunds, and total count and amount of seller payment holds.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Total adjustment amount for a given payee within a specified period.
    adjustment_amount: Optional[Amount] = None
    # The credit debit sign indicator for adjustment.
    adjustment_booking_entry: Optional[BookingEntryEnum] = None
    # Total adjustment count for a given payee within a specified period.
    adjustment_count: Optional[int] = None
    # The total balance transfer amount for a given payee within the specified period.
    balance_transfer_amount: Optional[Amount] = None
    # The credit debit sign indicator for the balance transfer.
    balance_transfer_booking_entry: Optional[BookingEntryEnum] = None
    # The total balance transfer count for a given payee within the specified period.
    balance_transfer_count: Optional[int] = None
    # This amount is the total dollar value of all the seller's sales and/or credits that match the input criteria.
    credit_amount: Optional[Amount] = None
    # The enumeration value indicates whether the dollar amount in the <strong>creditAmount</strong> field is a charge (debit) to the seller or a credit.
    credit_booking_entry: Optional[BookingEntryEnum] = None
    # This integer value indicates the total number of the seller's sales and/or credits that match the input criteria.
    credit_count: Optional[int] = None
    # This amount is the total dollar value associated with any existing payment disputes.
    dispute_amount: Optional[Amount] = None
    # The enumeration value indicates whether the dollar amount in the <strong>disputeAmount</strong> field is a charge (debit) to the seller or a credit.
    dispute_booking_entry: Optional[BookingEntryEnum] = None
    # This integer value indicates the total number of payment disputes.
    dispute_count: Optional[int] = None
    # The sum of all <code>LOAN_REPAYMENT</code> transactions (i.e., debit and credit) that match the input criteria.
    loan_repayment_amount: Optional[Amount] = None
    # The enumeration value indicates whether the <code>loanRepaymentAmount</code> is a <code>DEBIT</code> against, or a <code>CREDIT</code> to, the seller's account.
    loan_repayment_booking_entry: Optional[BookingEntryEnum] = None
    # This integer value indicates the total number of <code>LOAN_REPAYMENT</code> transactions.
    loan_repayment_count: Optional[int] = None
    # The total non-sale charge amount for a given payee within a specified period.
    non_sale_charge_amount: Optional[Amount] = None
    # The credit/debit sign indicator for the non-sale charge.
    non_sale_charge_booking_entry: Optional[BookingEntryEnum] = None
    # The total non-sale charge count for a given payee within a specified period.
    non_sale_charge_count: Optional[int] = None
    # This amount is the total dollar value of order sales where the associated funds are on hold.
    on_hold_amount: Optional[Amount] = None
    # The enumeration value indicates whether the dollar amount in the <strong>onHoldAmount</strong> field is a charge (debit) to the seller or a credit.
    on_hold_booking_entry: Optional[BookingEntryEnum] = None
    # This integer value indicates the total number of order sales where the associated funds are on hold.
    on_hold_count: Optional[int] = None
    # <span class="tablenote"><b>Note:</b> The <code>PURCHASE</code> transaction type is currently only applicable in the US marketplace.</span><br>This amount is the total dollar value of all the purchases that have been initiated by a seller using spendable funds.
    purchase_amount: Optional[Amount] = None
    # This enumeration value indicates whether the dollar amount in the <b>purchase</b> field is a charge (debit) to the seller or a credit.
    purchase_booking_entry: Optional[BookingEntryEnum] = None
    # This integer value indicates the total number of purchases initiated by a seller using spendable funds.
    purchase_count: Optional[int] = None
    # This amount is the total dollar value of buyer refunds that match the input criteria.
    refund_amount: Optional[Amount] = None
    # The enumeration value indicates whether the dollar amount in the <strong>refundAmount</strong> field is a charge (debit) to the seller or a credit.
    refund_booking_entry: Optional[BookingEntryEnum] = None
    # This integer value indicates the total number of buyer refunds that match the input criteria.
    refund_count: Optional[int] = None
    # This is the total dollar value of the eBay shipping labels purchased by the seller.
    shipping_label_amount: Optional[Amount] = None
    # The enumeration value indicates whether the dollar amount in the <strong>shippingLabelAmount</strong> field is a charge (debit) to the seller or a credit.
    shipping_label_booking_entry: Optional[BookingEntryEnum] = None
    # This is the total number of eBay shipping labels purchased by the seller.
    shipping_label_count: Optional[int] = None
    # This amount is the total dollar value of buyer refund transfers that match the input criteria.
    transfer_amount: Optional[Amount] = None
    # The enumeration value indicates whether the dollar amount in the <strong>transferAmount</strong> field is a charge (debit) to the seller or a credit.
    transfer_booking_entry: Optional[BookingEntryEnum] = None
    # This integer value indicates the total number of buyer refund transfers that match the input criteria.
    transfer_count: Optional[int] = None
    # This amount is the total dollar value of on-demand payouts (withdrawals) that match the input criteria.
    withdrawal_amount: Optional[Amount] = None
    # The enumeration value indicates whether the dollar amount in the <strong>withdrawalAmount</strong> field is a charge (debit) to the seller or a credit.
    withdrawal_booking_entry: Optional[BookingEntryEnum] = None
    # This integer value indicates the total number of on-demand payouts (withdrawals) that match the input criteria.
    withdrawal_count: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TransactionSummaryResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TransactionSummaryResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TransactionSummaryResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .booking_entry_enum import BookingEntryEnum

        from .amount import Amount
        from .booking_entry_enum import BookingEntryEnum

        fields: dict[str, Callable[[Any], None]] = {
            "adjustmentAmount": lambda n : setattr(self, 'adjustment_amount', n.get_object_value(Amount)),
            "adjustmentBookingEntry": lambda n : setattr(self, 'adjustment_booking_entry', n.get_enum_value(BookingEntryEnum)),
            "adjustmentCount": lambda n : setattr(self, 'adjustment_count', n.get_int_value()),
            "balanceTransferAmount": lambda n : setattr(self, 'balance_transfer_amount', n.get_object_value(Amount)),
            "balanceTransferBookingEntry": lambda n : setattr(self, 'balance_transfer_booking_entry', n.get_enum_value(BookingEntryEnum)),
            "balanceTransferCount": lambda n : setattr(self, 'balance_transfer_count', n.get_int_value()),
            "creditAmount": lambda n : setattr(self, 'credit_amount', n.get_object_value(Amount)),
            "creditBookingEntry": lambda n : setattr(self, 'credit_booking_entry', n.get_enum_value(BookingEntryEnum)),
            "creditCount": lambda n : setattr(self, 'credit_count', n.get_int_value()),
            "disputeAmount": lambda n : setattr(self, 'dispute_amount', n.get_object_value(Amount)),
            "disputeBookingEntry": lambda n : setattr(self, 'dispute_booking_entry', n.get_enum_value(BookingEntryEnum)),
            "disputeCount": lambda n : setattr(self, 'dispute_count', n.get_int_value()),
            "loanRepaymentAmount": lambda n : setattr(self, 'loan_repayment_amount', n.get_object_value(Amount)),
            "loanRepaymentBookingEntry": lambda n : setattr(self, 'loan_repayment_booking_entry', n.get_enum_value(BookingEntryEnum)),
            "loanRepaymentCount": lambda n : setattr(self, 'loan_repayment_count', n.get_int_value()),
            "nonSaleChargeAmount": lambda n : setattr(self, 'non_sale_charge_amount', n.get_object_value(Amount)),
            "nonSaleChargeBookingEntry": lambda n : setattr(self, 'non_sale_charge_booking_entry', n.get_enum_value(BookingEntryEnum)),
            "nonSaleChargeCount": lambda n : setattr(self, 'non_sale_charge_count', n.get_int_value()),
            "onHoldAmount": lambda n : setattr(self, 'on_hold_amount', n.get_object_value(Amount)),
            "onHoldBookingEntry": lambda n : setattr(self, 'on_hold_booking_entry', n.get_enum_value(BookingEntryEnum)),
            "onHoldCount": lambda n : setattr(self, 'on_hold_count', n.get_int_value()),
            "purchaseAmount": lambda n : setattr(self, 'purchase_amount', n.get_object_value(Amount)),
            "purchaseBookingEntry": lambda n : setattr(self, 'purchase_booking_entry', n.get_enum_value(BookingEntryEnum)),
            "purchaseCount": lambda n : setattr(self, 'purchase_count', n.get_int_value()),
            "refundAmount": lambda n : setattr(self, 'refund_amount', n.get_object_value(Amount)),
            "refundBookingEntry": lambda n : setattr(self, 'refund_booking_entry', n.get_enum_value(BookingEntryEnum)),
            "refundCount": lambda n : setattr(self, 'refund_count', n.get_int_value()),
            "shippingLabelAmount": lambda n : setattr(self, 'shipping_label_amount', n.get_object_value(Amount)),
            "shippingLabelBookingEntry": lambda n : setattr(self, 'shipping_label_booking_entry', n.get_enum_value(BookingEntryEnum)),
            "shippingLabelCount": lambda n : setattr(self, 'shipping_label_count', n.get_int_value()),
            "transferAmount": lambda n : setattr(self, 'transfer_amount', n.get_object_value(Amount)),
            "transferBookingEntry": lambda n : setattr(self, 'transfer_booking_entry', n.get_enum_value(BookingEntryEnum)),
            "transferCount": lambda n : setattr(self, 'transfer_count', n.get_int_value()),
            "withdrawalAmount": lambda n : setattr(self, 'withdrawal_amount', n.get_object_value(Amount)),
            "withdrawalBookingEntry": lambda n : setattr(self, 'withdrawal_booking_entry', n.get_enum_value(BookingEntryEnum)),
            "withdrawalCount": lambda n : setattr(self, 'withdrawal_count', n.get_int_value()),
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
        writer.write_object_value("adjustmentAmount", self.adjustment_amount)
        writer.write_enum_value("adjustmentBookingEntry", self.adjustment_booking_entry)
        writer.write_int_value("adjustmentCount", self.adjustment_count)
        writer.write_object_value("balanceTransferAmount", self.balance_transfer_amount)
        writer.write_enum_value("balanceTransferBookingEntry", self.balance_transfer_booking_entry)
        writer.write_int_value("balanceTransferCount", self.balance_transfer_count)
        writer.write_object_value("creditAmount", self.credit_amount)
        writer.write_enum_value("creditBookingEntry", self.credit_booking_entry)
        writer.write_int_value("creditCount", self.credit_count)
        writer.write_object_value("disputeAmount", self.dispute_amount)
        writer.write_enum_value("disputeBookingEntry", self.dispute_booking_entry)
        writer.write_int_value("disputeCount", self.dispute_count)
        writer.write_object_value("loanRepaymentAmount", self.loan_repayment_amount)
        writer.write_enum_value("loanRepaymentBookingEntry", self.loan_repayment_booking_entry)
        writer.write_int_value("loanRepaymentCount", self.loan_repayment_count)
        writer.write_object_value("nonSaleChargeAmount", self.non_sale_charge_amount)
        writer.write_enum_value("nonSaleChargeBookingEntry", self.non_sale_charge_booking_entry)
        writer.write_int_value("nonSaleChargeCount", self.non_sale_charge_count)
        writer.write_object_value("onHoldAmount", self.on_hold_amount)
        writer.write_enum_value("onHoldBookingEntry", self.on_hold_booking_entry)
        writer.write_int_value("onHoldCount", self.on_hold_count)
        writer.write_object_value("purchaseAmount", self.purchase_amount)
        writer.write_enum_value("purchaseBookingEntry", self.purchase_booking_entry)
        writer.write_int_value("purchaseCount", self.purchase_count)
        writer.write_object_value("refundAmount", self.refund_amount)
        writer.write_enum_value("refundBookingEntry", self.refund_booking_entry)
        writer.write_int_value("refundCount", self.refund_count)
        writer.write_object_value("shippingLabelAmount", self.shipping_label_amount)
        writer.write_enum_value("shippingLabelBookingEntry", self.shipping_label_booking_entry)
        writer.write_int_value("shippingLabelCount", self.shipping_label_count)
        writer.write_object_value("transferAmount", self.transfer_amount)
        writer.write_enum_value("transferBookingEntry", self.transfer_booking_entry)
        writer.write_int_value("transferCount", self.transfer_count)
        writer.write_object_value("withdrawalAmount", self.withdrawal_amount)
        writer.write_enum_value("withdrawalBookingEntry", self.withdrawal_booking_entry)
        writer.write_int_value("withdrawalCount", self.withdrawal_count)
        writer.write_additional_data_value(self.additional_data)
    

