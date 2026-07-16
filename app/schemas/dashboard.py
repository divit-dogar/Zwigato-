from pydantic import BaseModel


class RestaurantDashboardResponse(BaseModel):
    total_orders: int
    pending_orders: int
    accepted_orders: int
    delivered_orders: int
    cancelled_orders: int
    total_revenue: float