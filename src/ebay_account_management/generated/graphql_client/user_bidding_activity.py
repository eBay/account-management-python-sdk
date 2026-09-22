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

from typing import Optional

from pydantic import Field

from .base_model import BaseModel
from .enums import BidStatus, CurrencyAlpha3Code


class UserBiddingActivity(BaseModel):
    user_bidding_activity: "UserBiddingActivityUserBiddingActivity" = Field(
        alias="userBiddingActivity"
    )


class UserBiddingActivityUserBiddingActivity(BaseModel):
    auctions: list["UserBiddingActivityUserBiddingActivityAuctions"]
    pagination_output: "UserBiddingActivityUserBiddingActivityPaginationOutput" = Field(
        alias="paginationOutput"
    )


class UserBiddingActivityUserBiddingActivityAuctions(BaseModel):
    item_id: str = Field(alias="itemId")
    auction_data_summary: Optional[
        "UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummary"
    ] = Field(alias="auctionDataSummary")


class UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummary(BaseModel):
    bid_statistics: "UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidStatistics" = Field(
        alias="bidStatistics"
    )
    leading_bid: Optional[
        "UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryLeadingBid"
    ] = Field(alias="leadingBid")
    item_id: str = Field(alias="itemId")
    bidder_auction_details: "UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetails" = Field(
        alias="bidderAuctionDetails"
    )


class UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidStatistics(
    BaseModel
):
    user_submitted_bid_count: int = Field(alias="userSubmittedBidCount")


class UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryLeadingBid(
    BaseModel
):
    bid_amount: "UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryLeadingBidBidAmount" = Field(
        alias="bidAmount"
    )
    bidder: "UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryLeadingBidBidder"


class UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryLeadingBidBidAmount(
    BaseModel
):
    converted: Optional[
        "UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryLeadingBidBidAmountConverted"
    ]
    original: Optional[
        "UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryLeadingBidBidAmountOriginal"
    ]


class UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryLeadingBidBidAmountConverted(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryLeadingBidBidAmountOriginal(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryLeadingBidBidder(
    BaseModel
):
    user_id: str = Field(alias="userId")
    username: Optional[str]


class UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetails(
    BaseModel
):
    user_bidding_status: Optional[BidStatus] = Field(alias="userBiddingStatus")
    max_bid: Optional[
        "UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetailsMaxBid"
    ] = Field(alias="maxBid")
    minimum_qualifying_bid_for_max_bid: "UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetailsMinimumQualifyingBidForMaxBid" = Field(
        alias="minimumQualifyingBidForMaxBid"
    )
    user_power_bids: list[
        "UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetailsUserPowerBids"
    ] = Field(alias="userPowerBids")


class UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetailsMaxBid(
    BaseModel
):
    original: Optional[
        "UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetailsMaxBidOriginal"
    ]


class UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetailsMaxBidOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetailsMinimumQualifyingBidForMaxBid(
    BaseModel
):
    original: Optional[
        "UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetailsMinimumQualifyingBidForMaxBidOriginal"
    ]


class UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetailsMinimumQualifyingBidForMaxBidOriginal(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetailsUserPowerBids(
    BaseModel
):
    original: Optional[
        "UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetailsUserPowerBidsOriginal"
    ]


class UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetailsUserPowerBidsOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class UserBiddingActivityUserBiddingActivityPaginationOutput(BaseModel):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


UserBiddingActivity.model_rebuild()
UserBiddingActivityUserBiddingActivity.model_rebuild()
UserBiddingActivityUserBiddingActivityAuctions.model_rebuild()
UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummary.model_rebuild()
UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryLeadingBid.model_rebuild()
UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryLeadingBidBidAmount.model_rebuild()
UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetails.model_rebuild()
UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetailsMaxBid.model_rebuild()
UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetailsMinimumQualifyingBidForMaxBid.model_rebuild()
UserBiddingActivityUserBiddingActivityAuctionsAuctionDataSummaryBidderAuctionDetailsUserPowerBids.model_rebuild()
