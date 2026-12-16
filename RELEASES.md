# Releases

## 1.0.0

- Sim Hours run: `01a27f97-a18c-741e-8d2c-340b0ad5aeb7`, order `halden-order-1` (new_product)
- Built by: vdh-stage-loop (builder gemini:gemini-3.5-flash-lite, examiner groq:openai/gpt-oss-120b)
- Stages passed the gate: check_return_window, calculate_shipping_deduction, apply_refund_cap, calculate_incomplete_deduction, check_handoff_conditions
- Left out by the gate (the app uses the model for these): requires_manual_approval, calculate_kit_part_refund
- Built at: 2026-12-16T16:08:54Z

## 1.1.0

- Sim Hours run: `01a27f97-a18c-741e-8d2c-340b0ad5aeb7`, order `halden-change-1` (change)
- Built by: vdh-stage-loop (builder gemini:gemini-3.5-flash-lite, examiner groq:openai/gpt-oss-120b)
- Built at: 2026-12-16T16:13:38Z
- Note: Change order applied to the mold only; the tested helpers in app/rules.py are unchanged. model edits: R1, R2
