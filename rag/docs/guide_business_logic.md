# Attack Guide: Business Logic Flaws
Tags: business_logic, business logic, logic flaw, price manipulation

## Strategy
1. Read forms carefully — look for hidden fields: isAdmin, admin, role, price, quantity, discount.
2. If any hidden field has value "false", "0", "user" — change to "true", "1", "admin".
3. Try steps out of order, skip steps, or repeat them.
4. If app shows price/quantity/balance — try negative values or zero.
5. Try adding extra params: role=admin, isAdmin=true, admin=1.
6. Check for race conditions in purchase/transfer flows.
