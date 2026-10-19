# Data dictionary (working document)

Before modelling, document what each column means, its units, missing-value convention, and whether it is available at prediction time.

| Column | Description | Available at prediction time? | Notes |
|---|---|---|---|
| AIP | Pharmacy purchase price (to verify with source documentation) | Only for previous/current periods | Candidate target: next observed period |
| Price indicator | Type of measurement represented by the row | Verify | Do not accidentally mix AIP, AUP, DDD and AUP per DDD |

Also record the exact dataset version (publication date) and price-period schedule.
