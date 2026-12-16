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
