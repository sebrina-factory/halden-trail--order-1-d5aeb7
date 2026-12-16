# Mold: Halden Trail

Goal: Read each return request, check the order, apply returns policy, refund or offer credit or exchange, ask the customer when something is missing, and pass special cases to the team.

## Success measures

- At least 70% of routine tickets closed without a person
- Zero refunds that break the policy

## Approval

Above 15000 cents (exclusive) waits for approval in `refund-approvals`. Source: change:halden-change-1

## Rules

| Id | When | Then | Source |
|---|---|---|---|
| ORDER | every delivery | We sell outdoor gear online and get about 400 return and refund requests a week. We want software that reads each request, checks the order, applies our returns policy, refunds or offers credit or an exchange, asks the customer when something is missing, and passes the odd ones to my team. Any refund over our approval limit needs one of us to approve it in our team chat first. Every decision should say which part of the policy it rests on. We measure success by how many routine tickets close without my team touching them, with zero refunds that break the policy. | order |
| R1 | Unused items in original condition are returned within 30 days of delivery | Give a full refund to the original payment method | ask:ivy#13 |
| R2 | Unused items are returned on day 31 to day 60 | Give store credit or an exchange, not a refund. After day 60, no return unless R3 applies. | ask:ivy#11 |
| R3 | An item is defective in normal use, worn or not | Offer a replacement first; if it is out of stock or declined, refund the item in full. | ask:ivy#14 |
| R4 | A customer asks to return a final-sale item | Final-sale items cannot be returned unless defective | ask:ivy#18 |
| R5 | The return is Halden Trail's error (wrong item, damaged on arrival, defective) | The label is free and the original shipping fee is refunded. Otherwise the shipping fee is not refunded and an $8 label fee ($800 cents) is deducted once per return. | ask:tomas#8 |
| R6 | Calculating refund or credit for returned items | A refund or credit never exceeds what was paid for the returned items, less anything already refunded on them. | ask:tomas#9 |
| R7 | An item is returned without parts it was sold with | Get a 15% deduction on that item | ask:ivy#20 |
| R9 | A return lacks an order number or an email that matches the order | Ask the customer and take no other action | ask:ivy#16 |
| R10 | Any single refund or credit is above $250 ($25000 cents) | Waits for approval in #refund-approvals. $250 exactly does not. | ask:tomas#7 |
| R11 | An injury or safety incident; a legal threat; an open payment dispute; more than 3 returns by the same customer in the last 90 days | Pass them to a person and make no refund decision | ask:rosa#2 |
| R12 | Only one piece of a kit, set or bundle comes back | A returned kit part is refunded at kit price × part list price ÷ the sum of the kit's list prices. | ask:ivy#19 |
| CHANGE-halden-change-1 | from now on (overrides older rules where they differ) | Our holiday returns policy starts now. Orders delivered from November 15 to December 31 get 45 days for a full refund; other orders keep 30. Store credit for late returns gets a 10% bonus on the credit amount, after the label fee. And finance wants to see more of the refunds: the approval limit drops to $150. Everything else stays the same. | change:halden-change-1 |

## Hand to a person

- An injury or safety incident, a legal threat, an open payment dispute, or more than 3 returns by the same customer in the last 90 days (ask:rosa#2)
