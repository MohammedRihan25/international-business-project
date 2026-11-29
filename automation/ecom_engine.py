#!/usr/bin/env python3
"""
FolliRoot™ Labs - Cross-Border DTC Operations & Cash-Flow Float Engine
Author: Md Rihan & AI Executive Co-Founder
"""

from typing import Dict, Any

def calculate_ecom_economics(
    units: int = 1,
    selling_price: float = 39.99,
    landed_cogs: float = 13.50,
    hold_days: int = 8,
    fx_rate: float = 85.00
) -> Dict[str, Any]:
    """Calculates granular cross-border unit economics and required float."""
    gross_revenue = selling_price * units
    total_cogs = landed_cogs * units
    
    # Fees per unit
    gateway_fee = (selling_price * 0.044 + 0.30) * units
    fx_spread = (selling_price * 0.035) * units
    dispute_reserve = (selling_price * 0.030) * units
    
    total_deductions = gateway_fee + fx_spread + dispute_reserve
    net_inward_usd = gross_revenue - total_deductions
    net_profit_usd = net_inward_usd - total_cogs
    net_profit_inr = net_profit_usd * fx_rate
    net_margin_pct = (net_profit_usd / gross_revenue) * 100.0 if gross_revenue > 0 else 0
    
    # Capital float required during 8-day payout hold
    # (Must pay supplier before customer funds release from PayPal)
    daily_orders = max(1, units)
    required_float_usd = daily_orders * landed_cogs * hold_days
    required_float_inr = required_float_usd * fx_rate
    
    return {
        "units": units,
        "gross_revenue": gross_revenue,
        "total_cogs": total_cogs,
        "gateway_fee": gateway_fee,
        "fx_spread": fx_spread,
        "dispute_reserve": dispute_reserve,
        "net_profit_usd": net_profit_usd,
        "net_profit_inr": net_profit_inr,
        "net_margin_pct": net_margin_pct,
        "required_float_usd": required_float_usd,
        "required_float_inr": required_float_inr
    }

def format_ecom_summary(econ: Dict[str, Any]) -> str:
    msg = f"🌿 *FolliRoot™ Labs — Financial & Float Model ({econ['units']} Units)*\n"
    msg += "━━━━━━━━━━━━━━━━━━━━━\n"
    msg += f"💵 *Gross Sales:* `${econ['gross_revenue']:.2f} USD`\n"
    msg += f"📦 *Landed COGS:* `${econ['total_cogs']:.2f} USD` (CJ Express Air)\n"
    msg += f"💳 *Gateway Fees (4.4% + $0.30):* `${econ['gateway_fee']:.2f} USD`\n"
    msg += f"💱 *FX Conversion Spread (3.5%):* `${econ['fx_spread']:.2f} USD`\n"
    msg += f"🛡️ *Dispute Buffer (3%):* `${econ['dispute_reserve']:.2f} USD`\n"
    msg += "━━━━━━━━━━━━━━━━━━━━━\n"
    msg += f"🚀 *Net Take-Home Profit:* `${econ['net_profit_usd']:.2f} USD` (~₹{econ['net_profit_inr']:,.2f} INR)\n"
    msg += f"📈 *Net Margin:* `{econ['net_margin_pct']:.1f}%`\n\n"
    msg += f"⚠️ *8-Day Payout Hold Float Needed:*\n"
    msg += f"• At {econ['units']} orders/day: `${econ['required_float_usd']:.2f} USD` (~₹{econ['required_float_inr']:,.2f} INR)\n"
    msg += f"💡 *Credit Card Hack:* Use 45-day interest-free card to fund float at ₹0 out-of-pocket."
    return msg

def format_tracking_sync(tracking_number: str, order_id: str = "ORD-1001", carrier: str = "USPS / CJPacket") -> str:
    msg = f"📦 *FolliRoot™ — PayPal Tracking Sync Protocol*\n"
    msg += "━━━━━━━━━━━━━━━━━━━━━\n"
    msg += f"🆔 *Order ID:* `{order_id}`\n"
    msg += f"🚚 *Carrier:* `{carrier}`\n"
    msg += f"🔖 *Tracking #:* `{tracking_number}`\n"
    msg += "━━━━━━━━━━━━━━━━━━━━━\n"
    msg += "⚡ *Action Required in PayPal Business:*\n"
    msg += "1. Open PayPal Activity → Select Transaction.\n"
    msg += "2. Click 'Add Tracking Info' → Carrier: `Other (CJPacket)`.\n"
    msg += "3. Status: `Shipped`.\n"
    msg += "🔒 *Result:* Collapses fund hold from 21 days down to 7 days."
    return msg

def get_customer_support_reply(query_type: str = "tracking") -> str:
    if query_type == "dosage":
        return (
            "Hi there! For maximum follicular absorption with your FolliRoot™ 3-in-1 Comb:\n"
            "1. Fill reservoir with 3–5ml of your preferred serum or minoxidil.\n"
            "2. Turn on 650nm Red Light Mode (vibration level 1).\n"
            "3. Comb gently across scalp for 3–5 minutes daily.\n"
            "The touchless micro-rollers deliver serum straight to the dermal papilla with zero finger waste!"
        )
    elif query_type == "refund":
        return (
            "Hi there! Every FolliRoot™ device is backed by our 30-Day Clinical Satisfaction Guarantee. "
            "If you experience any defect or are not completely satisfied, simply reply to this email with "
            "a brief video of the unit, and our US support team will issue a free replacement or full refund."
        )
    else:
        return (
            "Hi there! Your FolliRoot™ order is currently in transit via Express Air. "
            "Typical delivery takes 5–10 business days to US/UK addresses. "
            "You can track your real-time postal scans here: https://parcelsapp.com"
        )

if __name__ == "__main__":
    e = calculate_ecom_economics(units=5)
    print(format_ecom_summary(e))
