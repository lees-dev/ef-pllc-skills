# Activation tests: ef-mediation

After installing, try each prompt in a fresh conversation on a matter set for mediation. The skill should fire without being named.

## Should fire

1. "Mediation is in three weeks. Build the net-to-client numbers at the demand, the middle and our floor."
2. "Draft our confidential mediation statement to the mediator from the workbook and the med chron."
3. "Send the client the mediation letter and give me an agenda for the prep meeting."
4. "We're at mediation and it's going to settle. Give me a mediated settlement agreement to sign before we leave."

## Should not fire

1. "The settlement check came in; set up the final accounting checks." (ef-settlement-distribution)
2. "Draft a Stowers demand within the policy limits." (ef-stowers-demand)
