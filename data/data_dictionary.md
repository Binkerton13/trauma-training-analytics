\\# 📘 \\\*\\\*DATA DICTIONARY\\\*\\\*



\\\*A complete reference for all tables in the trauma‑training analytics pipeline.\\\*





---





\\## \\\*\\\*1. trainees\\\*\\\*



| Field | Type | Description |



|------|------|-------------|



| \\\*\\\*trainee\\\_id\\\*\\\* | string | Unique identifier for each trainee |



| \\\*\\\*first\\\_name\\\*\\\* | string | Synthetic first name |



| \\\*\\\*last\\\_name\\\*\\\* | string | Synthetic last name |



| \\\*\\\*service\\\_component\\\*\\\* | string | Active, Guard, or Reserve |



| \\\*\\\*role\\\*\\\* | string | Medic, Nurse, PA, Combat Lifesaver |



| \\\*\\\*unit\\\_type\\\*\\\* | string | Infantry, SOF, Hospital, Training Unit |



| \\\*\\\*years\\\_experience\\\*\\\* | integer | 0–15 years |



| \\\*\\\*prior\\\_trauma\\\_training\\\*\\\* | integer (0/1) | Indicates previous trauma‑training exposure |





---





\\## \\\*\\\*2. courses\\\*\\\*



| Field | Type | Description |



|------|------|-------------|



| \\\*\\\*course\\\_id\\\*\\\* | string | Unique course identifier |



| \\\*\\\*course\\\_name\\\*\\\* | string | Name of the training program |



| \\\*\\\*course\\\_type\\\*\\\* | string | Initial, Advanced, Refresher |



| \\\*\\\*duration\\\_days\\\*\\\* | integer | Planned course length |



| \\\*\\\*requires\\\_prior\\\_training\\\*\\\* | integer (0/1) | Eligibility requirement |





---





\\## \\\*\\\*3. cohorts\\\*\\\*



| Field | Type | Description |



|------|------|-------------|



| \\\*\\\*cohort\\\_id\\\*\\\* | string | Unique cohort identifier |



| \\\*\\\*course\\\_id\\\*\\\* | string | FK → courses |



| \\\*\\\*start\\\_date\\\*\\\* | date | Cohort start date |



| \\\*\\\*end\\\_date\\\_planned\\\*\\\* | date | Planned end date |



| \\\*\\\*location\\\*\\\* | string | Training site |



| \\\*\\\*max\\\_capacity\\\*\\\* | integer | Planned seats |



| \\\*\\\*instructor\\\_team\\\_id\\\*\\\* | string | Synthetic instructor team label |





---





\\## \\\*\\\*4. training\\\_events\\\*\\\*



| Field | Type | Description |



|------|------|-------------|



| \\\*\\\*event\\\_id\\\*\\\* | string | Unique event identifier |



| \\\*\\\*cohort\\\_id\\\*\\\* | string | FK → cohorts |



| \\\*\\\*module\\\_name\\\*\\\* | string | Name of module/scenario |



| \\\*\\\*event\\\_type\\\*\\\* | string | lecture, simulation, scenario, exam |



| \\\*\\\*event\\\_date\\\*\\\* | date | Scheduled date |



| \\\*\\\*planned\\\_duration\\\_hours\\\*\\\* | integer | Duration |



| \\\*\\\*is\\\_capstone\\\*\\\* | integer (0/1) | Indicates final evaluation |



| \\\*\\\*instructor\\\_id\\\*\\\* | string | Synthetic instructor identifier |





---





\\## \\\*\\\*5. trainee\\\_cohort\\\_assignments\\\*\\\*



| Field | Type | Description |



|------|------|-------------|



| \\\*\\\*trainee\\\_id\\\*\\\* | string | FK → trainees |



| \\\*\\\*cohort\\\_id\\\*\\\* | string | FK → cohorts |



| \\\*\\\*course\\\_id\\\*\\\* | string | FK → courses |





---





\\## \\\*\\\*6. assessments\\\*\\\*



| Field | Type | Description |



|------|------|-------------|



| \\\*\\\*assessment\\\_id\\\*\\\* | string | Unique assessment identifier |



| \\\*\\\*trainee\\\_id\\\*\\\* | string | FK → trainees |



| \\\*\\\*event\\\_id\\\*\\\* | string | FK → training\\\_events |



| \\\*\\\*score\\\_percent\\\*\\\* | float | 0–100 score |



| \\\*\\\*passed\\\*\\\* | integer (0/1) | Pass/fail indicator |



| \\\*\\\*time\\\_to\\\_complete\\\_minutes\\\*\\\* | integer | Time to complete event |



| \\\*\\\*critical\\\_errors\\\_count\\\*\\\* | integer | Number of critical errors |



| \\\*\\\*scenario\\\_severity\\\*\\\* | string | low, medium, high |



| \\\*\\\*attempt\\\_number\\\*\\\* | integer | 1 = initial, 2 = remediation |





---





\\## \\\*\\\*7. readiness\\\_scores\\\*\\\*



| Field | Type | Description |



|------|------|-------------|



| \\\*\\\*trainee\\\_id\\\*\\\* | string | FK → trainees |



| \\\*\\\*performance\\\_score\\\*\\\* | float | Weighted performance across all events |



| \\\*\\\*scenario\\\_proficiency\\\*\\\* | float | Avg score on high‑severity events |



| \\\*\\\*attendance\\\_rate\\\*\\\* | float | % of events attended |



| \\\*\\\*consistency\\\_score\\\*\\\* | float | Reliability metric |



| \\\*\\\*readiness\\\_score\\\*\\\* | float | Final composite readiness score |
