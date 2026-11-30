# Lab 07 - Inventory Desk

## Test Run
- Created an `InventoryDesk` object and called `desk.sell("p101", 5)` with a lowercase product code, as well as `desk.sell("P102", 20)` exceeding available stock. The insufficient stock case printed `"Insufficient stock!"` without changing the stock.

## Change After Testing
- Added `.strip().upper()` inside `sell()` and `restock()` so lowercase product codes like `"p101"` match dictionary keys (`"P101"`) properly.
