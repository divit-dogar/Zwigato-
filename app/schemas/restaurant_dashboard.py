from pydantic import BaseModel


class DashboardSummaryResponse(BaseModel):
    today_orders: int
    today_revenue: float

    total_orders: int
    total_revenue: float

    pending_orders: int
    accepted_orders: int
    preparing_orders: int
    delivered_orders: int
    cancelled_orders: int


class RevenueResponse(BaseModel):
    today: float
    this_week: float
    this_month: float


class TopSellingItemResponse(BaseModel):
    name: str
    quantity_sold: int


class RecentOrderResponse(BaseModel):
    order_id: str
    customer_name: str
    total_amount: float
    status: str