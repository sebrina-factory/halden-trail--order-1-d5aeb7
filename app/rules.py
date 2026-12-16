"""Deterministic helpers for this product, built stage by stage by the coding agent from the mold.

Each helper is a pure function registered in HELPERS with a one-line doc. The runtime model calls them
for every calculation instead of doing arithmetic itself. A helper is registered only after it passed
the examiner's checks (which the builder never sees). This file starts empty on purpose.
"""

from __future__ import annotations

from typing import Any, Callable

HELPERS: dict[str, dict[str, Any]] = {}


def helper(doc: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    def wrap(fn: Callable[..., Any]) -> Callable[..., Any]:
        HELPERS[fn.__name__] = {"fn": fn, "doc": doc}
        return fn
    return wrap

import datetime  # noqa: E402,F401
import math  # noqa: E402,F401


# --- stage: check_return_window ---
@helper("Determine return eligibility type based on timing, defects, and final sale status.")
def check_return_window(days_since_delivery: int, is_defective: bool, is_final_sale: bool) -> str:
    if is_defective:
        return "replacement_or_refund"
    if is_final_sale:
        return "no_return"
    if days_since_delivery <= 30:
        return "full_refund"
    if days_since_delivery <= 60:
        return "store_credit_or_exchange"
    return "no_return"


# --- stage: calculate_shipping_deduction ---
@helper("Calculate the shipping label fee in cents to be deducted from the refund.")
def calculate_shipping_deduction(is_halden_error: bool) -> int:
    return 0 if is_halden_error else 800


# --- stage: apply_refund_cap ---
@helper("Cap the refund amount so it never exceeds the amount paid less what was already refunded.")
def apply_refund_cap(item_paid_cents: int, already_refunded_cents: int, requested_amount_cents: int) -> int:
    max_refundable = item_paid_cents - already_refunded_cents
    if requested_amount_cents < 0:
        return requested_amount_cents
    return max(0, min(requested_amount_cents, max_refundable))


# --- stage: calculate_incomplete_deduction ---
@helper("Apply a 15% deduction if the item is returned incomplete, returning the final item value.")
def calculate_incomplete_deduction(item_value_cents: int, is_complete: bool) -> int:
    if is_complete:
        return item_value_cents
    return int(item_value_cents * 0.85)


# --- stage: check_handoff_conditions ---
@helper("Determine if the ticket must be handed off to a human agent.")
def check_handoff_conditions(has_safety_incident: bool, has_legal_threat: bool, has_payment_dispute: bool, recent_returns_count: int) -> bool:
    return bool(
        has_safety_incident
        or has_legal_threat
        or has_payment_dispute
        or recent_returns_count > 3
    )
