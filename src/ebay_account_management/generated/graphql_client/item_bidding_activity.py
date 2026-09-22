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

from typing import Literal, Optional

from pydantic import Field

from .base_model import BaseModel
from .enums import CountryAlpha2Code, CurrencyAlpha3Code


class ItemBiddingActivity(BaseModel):
    item_bidding_activity: "ItemBiddingActivityItemBiddingActivity" = Field(
        alias="itemBiddingActivity"
    )


class ItemBiddingActivityItemBiddingActivity(BaseModel):
    item_bidding_activity: "ItemBiddingActivityItemBiddingActivityItemBiddingActivity" = Field(
        alias="itemBiddingActivity"
    )


class ItemBiddingActivityItemBiddingActivityItemBiddingActivity(BaseModel):
    active_bid_history_records: "ItemBiddingActivityItemBiddingActivityItemBiddingActivityActiveBidHistoryRecords" = Field(
        alias="activeBidHistoryRecords"
    )
    cancelled_bid_history_records: "ItemBiddingActivityItemBiddingActivityItemBiddingActivityCancelledBidHistoryRecords" = Field(
        alias="cancelledBidHistoryRecords"
    )
    retracted_bid_history_records: "ItemBiddingActivityItemBiddingActivityItemBiddingActivityRetractedBidHistoryRecords" = Field(
        alias="retractedBidHistoryRecords"
    )
    leading_bid: Optional[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBid"
    ] = Field(alias="leadingBid")
    reserve_price_met: Optional[bool] = Field(alias="reservePriceMet")
    bid_statistics: Optional[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityBidStatistics"
    ] = Field(alias="bidStatistics")


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityActiveBidHistoryRecords(
    BaseModel
):
    bid_history_records: list[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityActiveBidHistoryRecordsBidHistoryRecords"
    ] = Field(alias="bidHistoryRecords")
    pagination_output: Optional[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityActiveBidHistoryRecordsPaginationOutput"
    ] = Field(alias="paginationOutput")


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityActiveBidHistoryRecordsBidHistoryRecords(
    BaseModel
):
    bid_amount: "ItemBiddingActivityItemBiddingActivityItemBiddingActivityActiveBidHistoryRecordsBidHistoryRecordsBidAmount" = Field(
        alias="bidAmount"
    )


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityActiveBidHistoryRecordsBidHistoryRecordsBidAmount(
    BaseModel
):
    converted: Optional[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityActiveBidHistoryRecordsBidHistoryRecordsBidAmountConverted"
    ]
    original: Optional[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityActiveBidHistoryRecordsBidHistoryRecordsBidAmountOriginal"
    ]


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityActiveBidHistoryRecordsBidHistoryRecordsBidAmountConverted(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityActiveBidHistoryRecordsBidHistoryRecordsBidAmountOriginal(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityActiveBidHistoryRecordsPaginationOutput(
    BaseModel
):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityCancelledBidHistoryRecords(
    BaseModel
):
    pagination_output: Optional[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityCancelledBidHistoryRecordsPaginationOutput"
    ] = Field(alias="paginationOutput")
    bid_history_records: list[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityCancelledBidHistoryRecordsBidHistoryRecords"
    ] = Field(alias="bidHistoryRecords")


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityCancelledBidHistoryRecordsPaginationOutput(
    BaseModel
):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityCancelledBidHistoryRecordsBidHistoryRecords(
    BaseModel
):
    bidder: "ItemBiddingActivityItemBiddingActivityItemBiddingActivityCancelledBidHistoryRecordsBidHistoryRecordsBidder"
    bid_amount: "ItemBiddingActivityItemBiddingActivityItemBiddingActivityCancelledBidHistoryRecordsBidHistoryRecordsBidAmount" = Field(
        alias="bidAmount"
    )


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityCancelledBidHistoryRecordsBidHistoryRecordsBidder(
    BaseModel
):
    user_id: str = Field(alias="userId")
    username: Optional[str]


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityCancelledBidHistoryRecordsBidHistoryRecordsBidAmount(
    BaseModel
):
    converted: Optional[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityCancelledBidHistoryRecordsBidHistoryRecordsBidAmountConverted"
    ]
    original: Optional[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityCancelledBidHistoryRecordsBidHistoryRecordsBidAmountOriginal"
    ]


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityCancelledBidHistoryRecordsBidHistoryRecordsBidAmountConverted(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityCancelledBidHistoryRecordsBidHistoryRecordsBidAmountOriginal(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityRetractedBidHistoryRecords(
    BaseModel
):
    pagination_output: Optional[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityRetractedBidHistoryRecordsPaginationOutput"
    ] = Field(alias="paginationOutput")
    bid_history_records: list[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityRetractedBidHistoryRecordsBidHistoryRecords"
    ] = Field(alias="bidHistoryRecords")


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityRetractedBidHistoryRecordsPaginationOutput(
    BaseModel
):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityRetractedBidHistoryRecordsBidHistoryRecords(
    BaseModel
):
    bid_amount: "ItemBiddingActivityItemBiddingActivityItemBiddingActivityRetractedBidHistoryRecordsBidHistoryRecordsBidAmount" = Field(
        alias="bidAmount"
    )


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityRetractedBidHistoryRecordsBidHistoryRecordsBidAmount(
    BaseModel
):
    converted: Optional[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityRetractedBidHistoryRecordsBidHistoryRecordsBidAmountConverted"
    ]
    original: Optional[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityRetractedBidHistoryRecordsBidHistoryRecordsBidAmountOriginal"
    ]


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityRetractedBidHistoryRecordsBidHistoryRecordsBidAmountConverted(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityRetractedBidHistoryRecordsBidHistoryRecordsBidAmountOriginal(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBid(BaseModel):
    buyer_bidding_summary: "ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBuyerBiddingSummary" = Field(
        alias="buyerBiddingSummary"
    )
    bidder: "ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBidder"
    bid_amount: "ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBidAmount" = Field(
        alias="bidAmount"
    )
    bid_metadata: "ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBidMetadata" = Field(
        alias="bidMetadata"
    )


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBuyerBiddingSummary(
    BaseModel
):
    bids_with_seller_percentage: int = Field(alias="bidsWithSellerPercentage")
    item_bids: list[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBuyerBiddingSummaryItemBids"
    ] = Field(alias="itemBids")
    total_bid_count: int = Field(alias="totalBidCount")
    retracted_bid_count: int = Field(alias="retractedBidCount")
    unique_listing_category_bid_count: int = Field(
        alias="uniqueListingCategoryBidCount"
    )
    unique_seller_bid_count: int = Field(alias="uniqueSellerBidCount")


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBuyerBiddingSummaryItemBids(
    BaseModel
):
    bid_count: int = Field(alias="bidCount")
    most_recent_bid_at: str = Field(alias="mostRecentBidAt")


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBidder(
    BaseModel
):
    username: Optional[str]
    user_id: str = Field(alias="userId")
    shipping_zone: Optional[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBidderShippingZone"
    ] = Field(alias="shippingZone")


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBidderShippingZone(
    BaseModel
):
    country_code: Optional[CountryAlpha2Code] = Field(alias="countryCode")
    postal_code: Optional[str] = Field(alias="postalCode")
    state_or_province: Optional[str] = Field(alias="stateOrProvince")


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBidAmount(
    BaseModel
):
    converted: Optional[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBidAmountConverted"
    ]
    original: Optional[
        "ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBidAmountOriginal"
    ]


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBidAmountConverted(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBidAmountOriginal(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBidMetadata(
    BaseModel
):
    typename__: Literal[
        "ActiveBidMetadata",
        "BidMetadata",
        "CancelledBidMetadata",
        "RetractedBidMetadata",
    ] = Field(alias="__typename")
    placed_at: str = Field(alias="placedAt")


class ItemBiddingActivityItemBiddingActivityItemBiddingActivityBidStatistics(BaseModel):
    user_submitted_bid_count: int = Field(alias="userSubmittedBidCount")


ItemBiddingActivity.model_rebuild()
ItemBiddingActivityItemBiddingActivity.model_rebuild()
ItemBiddingActivityItemBiddingActivityItemBiddingActivity.model_rebuild()
ItemBiddingActivityItemBiddingActivityItemBiddingActivityActiveBidHistoryRecords.model_rebuild()
ItemBiddingActivityItemBiddingActivityItemBiddingActivityActiveBidHistoryRecordsBidHistoryRecords.model_rebuild()
ItemBiddingActivityItemBiddingActivityItemBiddingActivityActiveBidHistoryRecordsBidHistoryRecordsBidAmount.model_rebuild()
ItemBiddingActivityItemBiddingActivityItemBiddingActivityCancelledBidHistoryRecords.model_rebuild()
ItemBiddingActivityItemBiddingActivityItemBiddingActivityCancelledBidHistoryRecordsBidHistoryRecords.model_rebuild()
ItemBiddingActivityItemBiddingActivityItemBiddingActivityCancelledBidHistoryRecordsBidHistoryRecordsBidAmount.model_rebuild()
ItemBiddingActivityItemBiddingActivityItemBiddingActivityRetractedBidHistoryRecords.model_rebuild()
ItemBiddingActivityItemBiddingActivityItemBiddingActivityRetractedBidHistoryRecordsBidHistoryRecords.model_rebuild()
ItemBiddingActivityItemBiddingActivityItemBiddingActivityRetractedBidHistoryRecordsBidHistoryRecordsBidAmount.model_rebuild()
ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBid.model_rebuild()
ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBuyerBiddingSummary.model_rebuild()
ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBidder.model_rebuild()
ItemBiddingActivityItemBiddingActivityItemBiddingActivityLeadingBidBidAmount.model_rebuild()
