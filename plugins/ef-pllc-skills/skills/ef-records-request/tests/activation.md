# Activation tests

Should fire ef-records-request:

1. "Order M, B, R records with affidavits from the ER, the orthopedic clinic and the MRI center."
2. "The client is still in physical therapy. What records are due for re-order this month, and who hasn't responded?"
3. "Set up the Medical Provider List and Status chart for the new client from the intake questionnaire."
4. "Is this HIPAA authorization good enough to send to the hospital? Check it."

Should not fire (another skill does this):

5. "Serve the billing affidavits and file the 18.001 notice." (ef-18001-affidavits)
6. "Put the new hospital records into the med chron." (ef-medical-chronology)
