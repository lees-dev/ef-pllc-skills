# Activation tests: ef-client-deposition-prep

After installing, try each prompt in a fresh conversation on a matter with a deposition notice in its file. The skill should fire without being named.

## Should fire

1. "Defense just noticed our client's deposition for next month. Send the client the depo prep letter."
2. "Put together the agenda for the prep meeting before the plaintiff's deposition, with the treatment timeline and the weak spots."
3. "The client is getting deposed via Zoom with an SDT attached. What do we need to do and what goes to the client?"
4. "Draft the letter explaining to our client how a deposition works and what to bring."

## Should not fire

1. "Summarize the deposition transcript of the defendant driver." (ef-deposition-summary)
2. "Notice the corporate representative's deposition with topics." (a notice we send, not client prep)
