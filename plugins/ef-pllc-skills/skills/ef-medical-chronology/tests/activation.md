# Activation tests

Should fire ef-medical-chronology:

1. "Start the med chron for the new rear-end case; the ER, chiro and MRI records are in the M, B, & R Records folder."
2. "We just got the pain management records. Add them to the client's medical chronology and flag anything that hurts us."
3. "Build the Med Chron in our template layout from these billing and medical records, with the header block filled."
4. "Go through the chronology and list every gap in treatment and pre-existing condition for the attorney."

Should not fire (another skill does this):

5. "Total the client's medical bills and set the 70% reductions for settlement." (ef-economic-damages)
6. "Send records requests with affidavits to the three new providers." (ef-records-request)
