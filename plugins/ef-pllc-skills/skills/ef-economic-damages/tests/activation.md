# Activation tests

Should fire ef-economic-damages:

1. "Update the client's Economic Damages spreadsheet with the new hospital bill and the health insurer's EOBs."
2. "What are the client's paid or incurred medical expenses? Build the damages sheet by provider."
3. "We have an offer on the table. Run the roll-up: fees, case expenses, Medicare, the funding loan and the client's share."
4. "Draft disclosure (4), the amount and method of calculating economic damages, from the damages spreadsheet."

Should not fire (another skill does this):

5. "Send the 70% reduction request letter to the chiropractor." (ef-liens-and-reductions)
6. "Prepare the settlement distribution statement for the client to sign." (ef-settlement-distribution)
