
# Detailed List of STR (Suspicious Transaction Report) Rules from the Document

Based on the document, here are the detailed rules and requirements for STR:

## **Legal Definition of Suspicious Transaction**

According to Rule 2(g), a **Suspicious Transaction** is a transaction (including attempted transactions, whether or not made in cash) which gives rise to:

1. Reasonable ground of suspicion that it may involve **proceeds of an offence** specified in the Schedule to the Act, regardless of value
2. Circumstances of **unusual or unjustified complexity**
3. **No economic rationale or bonafide purpose**
4. Reasonable ground of suspicion that it may involve **financing of activities relating to terrorism**

---

## **STR Reporting Requirements**

### **Timing**

- STRs must be submitted **within 7 working days** of the Principal Officer being satisfied that the transaction is suspicious
- Suspicious transactions should be reported **immediately on identification**
- Attempted transactions must also be reported, **irrespective of monetary value**

### **Key Obligations**

- Report all complex, unusually large transactions and unusual patterns with no apparent economic or lawful purpose
- Include attempted transactions (even if not completed)
- Report regardless of amount if proceeds of crime are suspected
- Report transactions suspected of terrorism financing

---

## **Alert Indicators for Branch/Department Level**

### **Customer Verification (CV) Alerts**

|Alert Code|Indicator|Rule/Scenario|
|---|---|---|
|**CV1.1**|Customer left without opening account|Customer abandoned application after being informed about KYC requirements|
|**CV2.1**|False/forged identification documents|Customer provided counterfeit, fabricated, altered or inaccurate documents|
|**CV2.2**|Identification documents not verifiable|Foreign or unverifiable identity documents presented|
|**CV3.1**|Address non-existent|Provided address found to be non-existent|
|**CV3.2**|Wrong address|Customer not staying at provided address|
|**CV3.3**|Frequent address changes|Customer frequently requests address changes|
|**CV4.1**|Difficult to identify beneficial owner|Complex legal structures obscuring beneficial ownership|

### **Law Enforcement Query (LQ) Alerts**

|Alert Code|Indicator|Rule/Scenario|
|---|---|---|
|**LQ1.1**|Criminal investigation|Customer under investigation for criminal offences|
|**LQ2.1**|Terrorism financing investigation|Customer under investigation for terrorism financing|

### **Media Reports (MR) Alerts**

|Alert Code|Indicator|Rule/Scenario|
|---|---|---|
|**MR1.1**|Adverse media - criminal|Customer details match persons reported for criminal offences|
|**MR2.1**|Adverse media - terrorism|Customer details match persons reported for terrorism/terrorist financing|

### **Employee Initiated (EI) Alerts**

|Alert Code|Indicator|Rule/Scenario|
|---|---|---|
|**EI1.1**|Incomplete transaction|Customer abandoned transaction after queries about source of funds|
|**EI2.1**|Nervous customer|Customer appears hurried or nervous|
|**EI2.2**|Over-cautious customer|Customer over-explains genuineness of transaction|
|**EI2.3**|Inconsistent information|Customer changes information or provides minimal/false/inconsistent details|
|**EI3.1**|Acting on behalf of third party|Customer has vague knowledge, takes instructions, or accompanied by unrelated individuals|
|**EI3.2**|Multiple customers as group|Multiple customers arrive together but pretend not to know each other|
|**EI4.1**|Avoiding nearer branches|Customer travels unexplained distances for transactions|
|**EI4.2**|Different identifications|Customer offers different IDs on different occasions to avoid transaction linkage|
|**EI4.3**|Wants to avoid reporting|Customer inquires or tries to convince staff to avoid reporting|
|**EI4.4**|Cannot explain source of funds|Customer unable to satisfactorily explain source of funds|
|**EI5.1**|Unnecessarily complex|Transaction unnecessarily complex for stated purpose|
|**EI5.2**|No economic rationale|Amount/frequency/reason doesn't make sense for the customer|
|**EI5.3**|Inconsistent with business|Transaction inconsistent with customer's business|

### **Other Alerts**

|Alert Code|Indicator|Rule/Scenario|
|---|---|---|
|**PC1.1**|Public complaint|Complaint received about account abuse for fraud|
|**BA1.1**|Agent alert|Alert raised by agents about suspicion|
|**BA1.2**|Other institution alert|Alert from other institutions, subsidiaries, or business associates|

---

## **Alert Indicators for Centralized AML Cell**

### **Watch List (WL) Alerts**

|Alert Code|Indicator|Rule/Scenario|NBFC-D|NBFC-ND|
|---|---|---|---|---|
|**WL1.1**|UN list match|Match with individuals/entities on UNSCR Lists|✓|✓|
|**WL1.2**|UAPA list match|Match with designated individuals/entities under UAPA|✓|✓|
|**WL1.3**|Other TF list match|Match with Interpol, EU, OFAC terrorism financing lists|✓|✓|
|**WL2.1**|Criminal list match|Match with Interpol, EU, OFAC criminal lists|✓|✓|

### **Transaction Monitoring (TM) Alerts**

|Alert Code|Indicator|Rule/Scenario|NBFC-D|NBFC-ND|
|---|---|---|---|---|
|**TM1.1**|High value cash deposits (day)|Cash deposits > INR [X1] (individuals) or [X2] (non-individuals) per day, or Top [N] deposits|✓||
|**TM1.3**|High value non-cash deposits (day)|Non-cash deposits > INR [X1] (individuals) or [X2] (non-individuals) per day|✓||
|**TM2.1**|High value cash deposits (month)|Cash deposits > INR [X1] (individuals) or [X2] (non-individuals) per month|✓||
|**TM2.3**|High value non-cash deposits (month)|Non-cash deposits > INR [X1] (individuals) or [X2] (non-individuals) per month|✓||
|**TM3.1**|Sudden high value transaction|Transaction > [Z]% of previous largest transaction for client|✓|✓|
|**TM3.2**|Sudden increase in value (month)|Monthly transaction value > [Z]% of average for client|✓|✓|
|**TM3.3**|Sudden increase in number (month)|Monthly transaction count > [Z]% of average for client|✓|✓|
|**TM6.1**|High cash inconsistent with profile|Cash transactions > INR [X] by students, housewives, pensioners, salary persons, minors|✓||

### **Typology (TY) Alerts**

|Alert Code|Indicator|Rule/Scenario|NBFC-D|NBFC-ND|
|---|---|---|---|---|
|**TY1.1**|Structuring below Rs. 10 lakh|Cash deposits between Rs. 9,00,000-9,99,999.99 in multiple accounts > [N] times per month|✓||
|**TY3.1**|Different details to avoid linkage|Customer provided different IDs or dates of birth at different instances|✓|✓|
|**TY3.2**|Multiple customers working together|Common address/telephone/IDs used by multiple unrelated customers|✓|✓|
|**TY7.1**|Loan repayment in cash|Loan repayments in cash > INR [X] in [Y] months||✓|

### **Risk Management (RM) Alerts**

|Alert Code|Indicator|Rule/Scenario|NBFC-D|NBFC-ND|
|---|---|---|---|---|
|**RM1.3**|High cash in real estate|Cash transactions > INR [X] related to real estate in [Y] days|✓|✓|
|**RM4.2**|High TF risk location|Transactions involving locations with high terrorism financing risk|✓|✓|

### **Law Enforcement (LQ) Alerts**

|Alert Code|Indicator|Rule/Scenario|NBFC-D|NBFC-ND|
|---|---|---|---|---|
|**LQ**|Enforcement inquiry|Receipt of inquiry/attachment from CBI, Police, ED, IT, regulatory authorities|✓|✓|

---

## **Illustrative Examples of Suspicious Transactions**

1. **Structuring**: Customer intentionally structures transactions below Rs. 10,00,000 threshold
2. **Identity concerns**: Branch no longer satisfied about true identity of account holder
3. **Complex transactions**: Unusually large or complex transactions with no apparent economic/lawful purpose
4. **Cash inconsistent with activity**: Large cash amounts inconsistent with normal customer activity
5. **High account turnover**: Very high turnover inconsistent with facility size/deposits
6. **Inconsistent with business**: Transactions not consistent with customer knowledge, business, risk profile
7. **Money mules**: Accounts used to launder proceeds of fraud schemes
8. **Abandoned transactions**: Transactions abandoned when asked for details/documents
9. **Proceeds of crime**: Reasonable grounds to believe transaction involves proceeds of crime (any amount)
10. **Terrorism financing**: Transactions giving rise to suspicion of terrorism financing
11. **Under investigation**: Accounts of persons under regulatory investigation
12. **Watch list matches**: Names similar to UN/Mumbai Police/RBI cautioned lists

---

## **Subjective Tests for Identifying STRs**

Transactions should be reviewed for:

1. **Pattern inconsistency**: Not consistent with normal business/personal/remittance/tourist activity
2. **Profile mismatch**: Amount/frequency/reason doesn't match customer profile
3. **Geographic anomalies**: Unexplained distances traveled for transactions
4. **Common signatories**: Several accounts with same authorized signatories
5. **Walk-in customers**: Especially those claiming no prior bank account
6. **High-value to low-profile**: e.g., High value transactions by maid servant, tailor, student

---

## **STR Content Requirements**

### **Minimum Information Required**

1. Customer's profile (name, address)
2. **Specific occupation** (not generic terms like "business" or "self-employed")
3. Risk categorization (product type and occupation)
4. For students/housewives: father/husband details
5. Whether previous STRs filed for same customer
6. Financial exposure/services availed
7. Additional information:
    - Risk Control Unit investigation
    - Enhanced due diligence conducted
    - Public domain information
    - Customer behavior during onboarding/account tenure
8. KYC compliance status
9. Address verification status
10. Source of alert
11. Red flag indicator that generated alert
12. Type of suspicion:
    - Proceeds of scheduled offence?
    - Unusual/unjustified complexity?
    - No economic rationale/bonafide purpose?
    - Terrorism financing?
    - Attempted but not completed?
13. Grounds of suspicion and sequence of events
14. Investigation details
15. Law Enforcement Agency information (if applicable)
16. Priority assessment
17. Whether all suspicious transactions covered or sample
18. Additional documents to be submitted

### **Comprehensive Grounds of Suspicion**

Must cover:

1. Background/profile/occupation of customer and related parties
2. When relationship began
3. How suspicion was detected
4. Information linked/collected during review
5. Explanation provided by subject (without tipping off)
6. Summary of suspicion
7. Whether isolated or related to other transactions
8. Who benefited and how
9. Volume of transactions in financial year/period
10. Volume of cash transactions
11. Any additional information for Law Enforcement

---

## **Prohibited Actions**

1. **No tipping off**: Directors, officers, employees (permanent and temporary) are **PROHIBITED** from disclosing that an STR or related information is being reported to FIU-IND
2. **No selective interpretation**: Don't interpret clauses on individual transaction basis
3. **No transaction splitting**: Refuse requests for cash deposits by splitting transactions to circumvent thresholds
4. **Maintain confidentiality**: NBFCs must ensure absolute confidentiality of monitoring processes and thresholds

---

## **Record Retention**

- All alerts and case management records must be preserved for the period prescribed in PMLA from:
    - Date of transaction, OR
    - Date of filing STR
    - **Whichever is later**

---

## **High-Risk Customer Categories** (Appendix C)

### **High Risk**

1. UN Security Council Resolutions lists
2. UAPA Section 51A listed entities
3. Interpol watch lists
4. Customers with dubious reputation
5. Entities identified by regulators/FIU as high-risk
6. Unusual business circumstances
7. Politically Exposed Persons (PEPs) and relatives
8. Non face-to-face customers
9. High net worth individuals
10. Firms with sleeping partners
11. Close family shareholding companies
12. Complex ownership structures without commercial rationale
13. Shell companies with no physical presence
14. Gatekeeper accounts (lawyers, accountants)
15. Professional service provider managed accounts
16. Trusts, charities, NGOs receiving donations
17. Gambling/gaming operators
18. High-value goods dealers (jewels, gems, art, real estate)
19. Businesses associated with higher corruption (arms dealers)
20. Industries related to nuclear proliferation
21. Multi-level marketing companies

### **Medium Risk**

1. Stock brokerage
2. Import/Export
3. Gas stations
4. Car/boat/plane dealerships
5. Electronics (wholesale)
6. Travel agencies
7. Telemarketers
8. Telecommunications service providers, internet cafés, IDD services

---

## **Important Notes**

- **Threshold limits are confidential** - Should NOT be shared with other teams to prevent circumvention
- **Report immediately** - Don't delay once suspicion is established
- **Include attempted transactions** - Even if not completed
- **Any amount** - No minimum threshold for STR (unlike CTR)
- **Principal Officer decision** - Final decision rests with PO after analysis
- **Document reasons** - If not reporting, clearly record reasons why

This comprehensive list covers all STR rules detailed in the document.# Detailed List of STR (Suspicious Transaction Report) Rules from the Document

Based on the document, here are the detailed rules and requirements for STR:

## **Legal Definition of Suspicious Transaction**

According to Rule 2(g), a **Suspicious Transaction** is a transaction (including attempted transactions, whether or not made in cash) which gives rise to:

1. Reasonable ground of suspicion that it may involve **proceeds of an offence** specified in the Schedule to the Act, regardless of value
2. Circumstances of **unusual or unjustified complexity**
3. **No economic rationale or bonafide purpose**
4. Reasonable ground of suspicion that it may involve **financing of activities relating to terrorism**

---

## **STR Reporting Requirements**

### **Timing**

- STRs must be submitted **within 7 working days** of the Principal Officer being satisfied that the transaction is suspicious
- Suspicious transactions should be reported **immediately on identification**
- Attempted transactions must also be reported, **irrespective of monetary value**

### **Key Obligations**

- Report all complex, unusually large transactions and unusual patterns with no apparent economic or lawful purpose
- Include attempted transactions (even if not completed)
- Report regardless of amount if proceeds of crime are suspected
- Report transactions suspected of terrorism financing

---

## **Alert Indicators for Branch/Department Level**

### **Customer Verification (CV) Alerts**

|Alert Code|Indicator|Rule/Scenario|
|---|---|---|
|**CV1.1**|Customer left without opening account|Customer abandoned application after being informed about KYC requirements|
|**CV2.1**|False/forged identification documents|Customer provided counterfeit, fabricated, altered or inaccurate documents|
|**CV2.2**|Identification documents not verifiable|Foreign or unverifiable identity documents presented|
|**CV3.1**|Address non-existent|Provided address found to be non-existent|
|**CV3.2**|Wrong address|Customer not staying at provided address|
|**CV3.3**|Frequent address changes|Customer frequently requests address changes|
|**CV4.1**|Difficult to identify beneficial owner|Complex legal structures obscuring beneficial ownership|

### **Law Enforcement Query (LQ) Alerts**

|Alert Code|Indicator|Rule/Scenario|
|---|---|---|
|**LQ1.1**|Criminal investigation|Customer under investigation for criminal offences|
|**LQ2.1**|Terrorism financing investigation|Customer under investigation for terrorism financing|

### **Media Reports (MR) Alerts**

|Alert Code|Indicator|Rule/Scenario|
|---|---|---|
|**MR1.1**|Adverse media - criminal|Customer details match persons reported for criminal offences|
|**MR2.1**|Adverse media - terrorism|Customer details match persons reported for terrorism/terrorist financing|

### **Employee Initiated (EI) Alerts**

|Alert Code|Indicator|Rule/Scenario|
|---|---|---|
|**EI1.1**|Incomplete transaction|Customer abandoned transaction after queries about source of funds|
|**EI2.1**|Nervous customer|Customer appears hurried or nervous|
|**EI2.2**|Over-cautious customer|Customer over-explains genuineness of transaction|
|**EI2.3**|Inconsistent information|Customer changes information or provides minimal/false/inconsistent details|
|**EI3.1**|Acting on behalf of third party|Customer has vague knowledge, takes instructions, or accompanied by unrelated individuals|
|**EI3.2**|Multiple customers as group|Multiple customers arrive together but pretend not to know each other|
|**EI4.1**|Avoiding nearer branches|Customer travels unexplained distances for transactions|
|**EI4.2**|Different identifications|Customer offers different IDs on different occasions to avoid transaction linkage|
|**EI4.3**|Wants to avoid reporting|Customer inquires or tries to convince staff to avoid reporting|
|**EI4.4**|Cannot explain source of funds|Customer unable to satisfactorily explain source of funds|
|**EI5.1**|Unnecessarily complex|Transaction unnecessarily complex for stated purpose|
|**EI5.2**|No economic rationale|Amount/frequency/reason doesn't make sense for the customer|
|**EI5.3**|Inconsistent with business|Transaction inconsistent with customer's business|

### **Other Alerts**

|Alert Code|Indicator|Rule/Scenario|
|---|---|---|
|**PC1.1**|Public complaint|Complaint received about account abuse for fraud|
|**BA1.1**|Agent alert|Alert raised by agents about suspicion|
|**BA1.2**|Other institution alert|Alert from other institutions, subsidiaries, or business associates|

---

## **Alert Indicators for Centralized AML Cell**

### **Watch List (WL) Alerts**

|Alert Code|Indicator|Rule/Scenario|NBFC-D|NBFC-ND|
|---|---|---|---|---|
|**WL1.1**|UN list match|Match with individuals/entities on UNSCR Lists|✓|✓|
|**WL1.2**|UAPA list match|Match with designated individuals/entities under UAPA|✓|✓|
|**WL1.3**|Other TF list match|Match with Interpol, EU, OFAC terrorism financing lists|✓|✓|
|**WL2.1**|Criminal list match|Match with Interpol, EU, OFAC criminal lists|✓|✓|

### **Transaction Monitoring (TM) Alerts**

|Alert Code|Indicator|Rule/Scenario|NBFC-D|NBFC-ND|
|---|---|---|---|---|
|**TM1.1**|High value cash deposits (day)|Cash deposits > INR [X1] (individuals) or [X2] (non-individuals) per day, or Top [N] deposits|✓||
|**TM1.3**|High value non-cash deposits (day)|Non-cash deposits > INR [X1] (individuals) or [X2] (non-individuals) per day|✓||
|**TM2.1**|High value cash deposits (month)|Cash deposits > INR [X1] (individuals) or [X2] (non-individuals) per month|✓||
|**TM2.3**|High value non-cash deposits (month)|Non-cash deposits > INR [X1] (individuals) or [X2] (non-individuals) per month|✓||
|**TM3.1**|Sudden high value transaction|Transaction > [Z]% of previous largest transaction for client|✓|✓|
|**TM3.2**|Sudden increase in value (month)|Monthly transaction value > [Z]% of average for client|✓|✓|
|**TM3.3**|Sudden increase in number (month)|Monthly transaction count > [Z]% of average for client|✓|✓|
|**TM6.1**|High cash inconsistent with profile|Cash transactions > INR [X] by students, housewives, pensioners, salary persons, minors|✓||

### **Typology (TY) Alerts**

|Alert Code|Indicator|Rule/Scenario|NBFC-D|NBFC-ND|
|---|---|---|---|---|
|**TY1.1**|Structuring below Rs. 10 lakh|Cash deposits between Rs. 9,00,000-9,99,999.99 in multiple accounts > [N] times per month|✓||
|**TY3.1**|Different details to avoid linkage|Customer provided different IDs or dates of birth at different instances|✓|✓|
|**TY3.2**|Multiple customers working together|Common address/telephone/IDs used by multiple unrelated customers|✓|✓|
|**TY7.1**|Loan repayment in cash|Loan repayments in cash > INR [X] in [Y] months||✓|

### **Risk Management (RM) Alerts**

|Alert Code|Indicator|Rule/Scenario|NBFC-D|NBFC-ND|
|---|---|---|---|---|
|**RM1.3**|High cash in real estate|Cash transactions > INR [X] related to real estate in [Y] days|✓|✓|
|**RM4.2**|High TF risk location|Transactions involving locations with high terrorism financing risk|✓|✓|

### **Law Enforcement (LQ) Alerts**

|Alert Code|Indicator|Rule/Scenario|NBFC-D|NBFC-ND|
|---|---|---|---|---|
|**LQ**|Enforcement inquiry|Receipt of inquiry/attachment from CBI, Police, ED, IT, regulatory authorities|✓|✓|

---

## **Illustrative Examples of Suspicious Transactions**

1. **Structuring**: Customer intentionally structures transactions below Rs. 10,00,000 threshold
2. **Identity concerns**: Branch no longer satisfied about true identity of account holder
3. **Complex transactions**: Unusually large or complex transactions with no apparent economic/lawful purpose
4. **Cash inconsistent with activity**: Large cash amounts inconsistent with normal customer activity
5. **High account turnover**: Very high turnover inconsistent with facility size/deposits
6. **Inconsistent with business**: Transactions not consistent with customer knowledge, business, risk profile
7. **Money mules**: Accounts used to launder proceeds of fraud schemes
8. **Abandoned transactions**: Transactions abandoned when asked for details/documents
9. **Proceeds of crime**: Reasonable grounds to believe transaction involves proceeds of crime (any amount)
10. **Terrorism financing**: Transactions giving rise to suspicion of terrorism financing
11. **Under investigation**: Accounts of persons under regulatory investigation
12. **Watch list matches**: Names similar to UN/Mumbai Police/RBI cautioned lists

---

## **Subjective Tests for Identifying STRs**

Transactions should be reviewed for:

1. **Pattern inconsistency**: Not consistent with normal business/personal/remittance/tourist activity
2. **Profile mismatch**: Amount/frequency/reason doesn't match customer profile
3. **Geographic anomalies**: Unexplained distances traveled for transactions
4. **Common signatories**: Several accounts with same authorized signatories
5. **Walk-in customers**: Especially those claiming no prior bank account
6. **High-value to low-profile**: e.g., High value transactions by maid servant, tailor, student

---

## **STR Content Requirements**

### **Minimum Information Required**

1. Customer's profile (name, address)
2. **Specific occupation** (not generic terms like "business" or "self-employed")
3. Risk categorization (product type and occupation)
4. For students/housewives: father/husband details
5. Whether previous STRs filed for same customer
6. Financial exposure/services availed
7. Additional information:
    - Risk Control Unit investigation
    - Enhanced due diligence conducted
    - Public domain information
    - Customer behavior during onboarding/account tenure
8. KYC compliance status
9. Address verification status
10. Source of alert
11. Red flag indicator that generated alert
12. Type of suspicion:
    - Proceeds of scheduled offence?
    - Unusual/unjustified complexity?
    - No economic rationale/bonafide purpose?
    - Terrorism financing?
    - Attempted but not completed?
13. Grounds of suspicion and sequence of events
14. Investigation details
15. Law Enforcement Agency information (if applicable)
16. Priority assessment
17. Whether all suspicious transactions covered or sample
18. Additional documents to be submitted

### **Comprehensive Grounds of Suspicion**

Must cover:

1. Background/profile/occupation of customer and related parties
2. When relationship began
3. How suspicion was detected
4. Information linked/collected during review
5. Explanation provided by subject (without tipping off)
6. Summary of suspicion
7. Whether isolated or related to other transactions
8. Who benefited and how
9. Volume of transactions in financial year/period
10. Volume of cash transactions
11. Any additional information for Law Enforcement

---

## **Prohibited Actions**

1. **No tipping off**: Directors, officers, employees (permanent and temporary) are **PROHIBITED** from disclosing that an STR or related information is being reported to FIU-IND
2. **No selective interpretation**: Don't interpret clauses on individual transaction basis
3. **No transaction splitting**: Refuse requests for cash deposits by splitting transactions to circumvent thresholds
4. **Maintain confidentiality**: NBFCs must ensure absolute confidentiality of monitoring processes and thresholds

---

## **Record Retention**

- All alerts and case management records must be preserved for the period prescribed in PMLA from:
    - Date of transaction, OR
    - Date of filing STR
    - **Whichever is later**

---

## **High-Risk Customer Categories** (Appendix C)

### **High Risk**

1. UN Security Council Resolutions lists
2. UAPA Section 51A listed entities
3. Interpol watch lists
4. Customers with dubious reputation
5. Entities identified by regulators/FIU as high-risk
6. Unusual business circumstances
7. Politically Exposed Persons (PEPs) and relatives
8. Non face-to-face customers
9. High net worth individuals
10. Firms with sleeping partners
11. Close family shareholding companies
12. Complex ownership structures without commercial rationale
13. Shell companies with no physical presence
14. Gatekeeper accounts (lawyers, accountants)
15. Professional service provider managed accounts
16. Trusts, charities, NGOs receiving donations
17. Gambling/gaming operators
18. High-value goods dealers (jewels, gems, art, real estate)
19. Businesses associated with higher corruption (arms dealers)
20. Industries related to nuclear proliferation
21. Multi-level marketing companies

### **Medium Risk**

1. Stock brokerage
2. Import/Export
3. Gas stations
4. Car/boat/plane dealerships
5. Electronics (wholesale)
6. Travel agencies
7. Telemarketers
8. Telecommunications service providers, internet cafés, IDD services

---

## **Important Notes**

- **Threshold limits are confidential** - Should NOT be shared with other teams to prevent circumvention
- **Report immediately** - Don't delay once suspicion is established
- **Include attempted transactions** - Even if not completed
- **Any amount** - No minimum threshold for STR (unlike CTR)
- **Principal Officer decision** - Final decision rests with PO after analysis
- **Document reasons** - If not reporting, clearly record reasons why

This comprehensive list covers all STR rules detailed in the document.





# ROADMAP for implementation
https://gemini.google.com/app/3ded11743a75c4e3

This technical roadmap outlines the phased implementation of an automated Anti-Money Laundering (AML) system designed to meet the STR requirements detailed in your FRD.

### Phase 1: Data Integration & Watchlist Engine

**Objective:** Establish the data foundation for identity and sanctions screening.

- **ETL Pipeline Development:** Integrate real-time data from Core Banking Systems (CBS) and Loan Management Systems (LMS) to capture customer profiles and transaction logs.
    
- **Watchlist Ingestion Service:** Build automated scrapers/connectors for:
    
    - **Global Lists:** UN, Interpol, EU, OFAC.
        
    - **Domestic Lists:** UAPA Section 51A, RBI Cautioned Lists.
        
- **Fuzzy Matching Logic:** Implement algorithms to handle name variations and phonetic similarities for **WL1.1–WL2.1** alerts.
    

---

### Phase 2: Alert Generation Engine (Rule-Based & Behavioral)

**Objective:** Deploy the logic for identifying suspicious patterns.

- **Static Rule Engine:** Program triggers for "hard" thresholds (e.g., **TM1.1** Cash > $X$).
    
- **Behavioral Analytics Layer:**
    
    - **Sudden Spikes:** Calculate moving averages to detect deviations $> Z\%$ for **TM3.1** and **TM3.2**.
        
    - **Structuring Logic:** Implement "look-back" windows to identify multiple transactions totaling just below **INR 10,00,000** (**TY1.1**).
        
- **Branch-Level UI:** Develop a simple portal for staff to trigger "Employee Initiated" (**EI**) alerts manually (e.g., for nervous customers or non-verifiable IDs).
    

---

### Phase 3: Case Management System (CMS)

**Objective:** Manage the investigation workflow and the 7-day reporting clock.

- **Workflow Automation:** * **Alert → Analyst → Principal Officer (PO).**
    
    - Implement an **SLA Timer** to track the 7-working-day legal requirement.
        
- **Investigation Module:** Fields for recording "Grounds of Suspicion," "Economic Rationale," and "KYC Compliance Status."
    
- **Tipping-Off Safeguards:** Role-based access control (RBAC) to ensure thresholds and investigation statuses are hidden from front-end branch staff.
    

---

### Phase 4: Regulatory Reporting & Compliance

**Objective:** Finalize STR generation and data retention.

- **FIU-IND Reporting Module:** Automatic generation of STR files in the prescribed XML/JSON format required by the Financial Intelligence Unit.
    
- **High-Risk Tagging:** Auto-categorize customers based on Appendix C (PEPs, Shell Companies, etc.) for enhanced monitoring.
    
- **Vault & Retention:** Implement a secure, immutable storage solution for alerts and reports to comply with **PMLA retention rules** (Date of Transaction + prescribed years).
    

---

### Summary of Technical Metrics

|**Category**|**Requirement**|**Technical Implementation**|
|---|---|---|
|**Speed**|7 Working Days|Automated SLA alerts for Principal Officer.|
|**Accuracy**|No Threshold for Crime|"Any Amount" trigger for Scheduled Offence alerts.|
|**Security**|Confidentiality|Encrypted database for threshold values (Avoid Leakage).|











# STR Detection System - Technical Implementation Roadmap

## FastAPI + React TypeScript + PostgreSQL Stack

---

# 🏗️ Enterprise Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                          PRESENTATION LAYER                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │             React TypeScript Web Application                        │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐             │    │
│  │  │   Customer   │  │     Alert    │  │     STR      │             │    │
│  │  │  Management  │  │  Monitoring  │  │  Reporting   │             │    │
│  │  └──────────────┘  └──────────────┘  └──────────────┘             │    │
│  │                                                                      │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐             │    │
│  │  │ Risk Profile │  │  Dashboard & │  │   Audit      │             │    │
│  │  │   Viewer     │  │  Analytics   │  │   Trails     │             │    │
│  │  └──────────────┘  └──────────────┘  └──────────────┘             │    │
│  │                                                                      │    │
│  │  Technology: React 18+ | TypeScript 5+ | Material-UI/Ant Design    │    │
│  │  State: Redux Toolkit | React Query | Zustand                      │    │
│  └────────────────────────────────────────────────────────────────────┘    │
│                                     │                                         │
│                                     │ HTTPS/REST/WebSocket                   │
│                                     ▼                                         │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│                          API GATEWAY LAYER                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │                     NGINX / AWS API Gateway                         │    │
│  │  • Load Balancing        • Rate Limiting      • SSL Termination    │    │
│  │  • Request Routing       • CORS Handling      • Authentication      │    │
│  └────────────────────────────────────────────────────────────────────┘    │
│                                     │                                         │
│                    ┌────────────────┼────────────────┐                      │
│                    ▼                ▼                ▼                       │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│                       APPLICATION LAYER (FastAPI)                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  ┌─────────────────────┐  ┌─────────────────────┐  ┌──────────────────┐   │
│  │   Authentication    │  │   Customer API      │  │  Transaction API │   │
│  │      Service        │  │    Service          │  │     Service      │   │
│  │  • JWT Auth         │  │  • CRUD Ops         │  │  • CRUD Ops      │   │
│  │  • RBAC             │  │  • Risk Profiling   │  │  • Validation    │   │
│  │  • OAuth2           │  │  • KYC Management   │  │  • Enrichment    │   │
│  └─────────────────────┘  └─────────────────────┘  └──────────────────┘   │
│                                                                           │
│  ┌─────────────────────┐  ┌─────────────────────┐  ┌──────────────────┐   │
│  │   STR Detection     │  │   Alert Management  │  │  Reporting API   │   │
│  │      Engine         │  │      Service        │  │     Service      │   │
│  │  • LangGraph Flow   │  │  • Case Management  │  │  • STR Reports   │   │
│  │  • Rule Engine      │  │  • Workflow Engine  │  │  • CTR Reports   │   │
│  │  • Risk Scoring     │  │  • Escalation       │  │  • Analytics     │   │
│  └─────────────────────┘  └─────────────────────┘  └──────────────────┘   │
│                                                                           │
│  ┌─────────────────────┐  ┌─────────────────────┐  ┌──────────────────┐   │
│  │   Watch List        │  │   Integration       │  │  Notification    │   │
│  │     Service         │  │      Service        │  │     Service      │   │
│  │  • UNSCR Sync       │  │  • CBS Integration  │  │  • Email/SMS     │   │
│  │  • UAPA Sync        │  │  • LMS Integration  │  │  • In-App Alerts │   │
│  │  • Screening        │  │  • External APIs    │  │  • Audit Logs    │   │
│  └─────────────────────┘  └─────────────────────┘  └──────────────────┘   │
│                                                                           │
│  Technology: FastAPI 0.104+ | Python 3.11+ | Pydantic V2                  │
│  Async: asyncio | aiohttp | asyncpg                                       │
└─────────────────────────────────────────────────────────────────────────────┘
                                     │
                    ┌────────────────┼────────────────┐
                    ▼                ▼                ▼

┌─────────────────────────────────────────────────────────────────────────────┐
│                          BUSINESS LOGIC LAYER                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                            │
│  ┌─────────────────────────────────────────────────────────────────┐       │
│  │              Agentic AI STR Detection Workflow                  │       │
│  │                                                                 │       │
│  │   ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐  │       │
│  │   │   Data   │───▶│Identity  │───▶│Watchlist │───▶│  Trans   │  │       │
│  │   │  Loader  │    │  Check   │    │  Screen  │    │ Monitor  │  │       │
│  │   └──────────┘    └──────────┘    └──────────┘    └──────────┘  │       │
│  │                                                                 │       │
│  │   ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐  │       │
│  │   │Structure │───▶│Behavior  │───▶│   Risk   │───▶│Law Enf.  │  │       │
│  │   │ Detect   │    │ Analysis │    │  Assess  │    │  Check   │  │       │
│  │   └──────────┘    └──────────┘    └──────────┘    └──────────┘  │       │
│  │                                         │                        │       │
│  │                                         ▼                        │       │
│  │                                  ┌──────────┐                    │       │
│  │                                  │Calculate │                    │       │
│  │                                  │Risk Score│                    │       │
│  │                                  └────┬─────┘                    │       │
│  │                                       ▼                          │       │
│  │                                  ┌──────────┐                    │       │
│  │                                  │Generate  │                    │       │
│  │                                  │STR Report│                    │       │
│  │                                  └──────────┘                    │       │
│  └─────────────────────────────────────────────────────────────────┘       │
│                                                                             │
│  Technology: LangGraph | LangChain | Custom Rule Engine                     │
└─────────────────────────────────────────────────────────────────────────────┘
                                     │
                                     ▼

┌─────────────────────────────────────────────────────────────────────────────┐
│                          DATA PERSISTENCE LAYER                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │                    PostgreSQL 15+ Database Cluster                  │    │
│  │                                                                      │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐             │    │
│  │  │  Customer    │  │ Transaction  │  │    Alert     │             │    │
│  │  │    Data      │  │    Data      │  │  Management  │             │    │
│  │  └──────────────┘  └──────────────┘  └──────────────┘             │    │
│  │                                                                      │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐             │    │
│  │  │ STR Reports  │  │  Watch List  │  │  Audit Logs  │             │    │
│  │  │  & Cases     │  │    Data      │  │  & History   │             │    │
│  │  └──────────────┘  └──────────────┘  └──────────────┘             │    │
│  │                                                                      │    │
│  │  Features: JSONB | Full-Text Search | Partitioning | Replication   │    │
│  └────────────────────────────────────────────────────────────────────┘    │
│                                                                               │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │                      Redis Cache Cluster                            │    │
│  │  • Session Management  • Rate Limiting  • Real-time Counters        │    │
│  │  • Watch List Cache    • User Sessions  • API Response Cache        │    │
│  └────────────────────────────────────────────────────────────────────┘    │
│                                                                               │
│  ORM/Query: SQLAlchemy 2.0+ | Alembic (Migrations)                          │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│                          BACKGROUND PROCESSING                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │                      Celery Task Queue                              │    │
│  │                                                                      │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐             │    │
│  │  │   Batch STR  │  │  Watch List  │  │    Report    │             │    │
│  │  │  Processing  │  │    Sync      │  │  Generation  │             │    │
│  │  └──────────────┘  └──────────────┘  └──────────────┘             │    │
│  │                                                                      │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐             │    │
│  │  │    Email     │  │  Data ETL    │  │  Scheduled   │             │    │
│  │  │Notifications │  │   Jobs       │  │   Tasks      │             │    │
│  │  └──────────────┘  └──────────────┘  └──────────────┘             │    │
│  │                                                                      │    │
│  │  Message Broker: Redis / RabbitMQ                                   │    │
│  │  Workers: Celery Beat (Scheduler) + Multiple Workers                │    │
│  └────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│                       MONITORING & OBSERVABILITY                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
│  │ Prometheus   │  │   Grafana    │  │     ELK      │  │   Sentry     │   │
│  │  (Metrics)   │  │ (Dashboards) │  │   (Logs)     │  │   (Errors)   │   │
│  └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘   │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│                       SECURITY & COMPLIANCE                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  • WAF (Web Application Firewall)    • Data Encryption (At Rest & Transit)  │
│  • SSL/TLS Certificates               • Audit Logging (All Actions)         │
│  • Role-Based Access Control (RBAC)   • Data Masking/Redaction              │
│  • Multi-Factor Authentication (MFA)  • Regular Security Scans               │
│  • Secrets Management (Vault/AWS SM)  • Compliance Reporting                │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│                       EXTERNAL INTEGRATIONS                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
│  │  FIU-IND     │  │  Core Bank   │  │     LMS      │  │   External   │   │
│  │  Reporting   │  │   System     │  │   System     │  │   Watch List │   │
│  └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘   │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

# 📋 Implementation Roadmap Checklist

## Phase 1: Environment Setup & Foundation (Week 1-2)

### 1.1 Development Environment

```bash
- [ ] Set up Python 3.11+ development environment
- [ ] Set up Node.js 18+ and npm/yarn
- [ ] Install PostgreSQL 15+ locally and on dev server
- [ ] Install Redis 7+ for caching
- [ ] Set up Git repository and branching strategy
- [ ] Configure IDE (VS Code / PyCharm)
- [ ] Install Docker Desktop for containerization
- [ ] Set up virtual environments (venv/conda)
```

### 1.2 Project Structure

```bash
- [ ] Create backend project structure (FastAPI)
      str-detection-backend/
      ├── app/
      │   ├── __init__.py
      │   ├── main.py
      │   ├── core/
      │   │   ├── config.py
      │   │   ├── security.py
      │   │   └── dependencies.py
      │   ├── api/
      │   │   ├── v1/
      │   │   │   ├── endpoints/
      │   │   │   │   ├── customers.py
      │   │   │   │   ├── transactions.py
      │   │   │   │   ├── alerts.py
      │   │   │   │   ├── str_reports.py
      │   │   │   │   └── auth.py
      │   │   │   └── router.py
      │   ├── models/
      │   │   ├── customer.py
      │   │   ├── transaction.py
      │   │   ├── alert.py
      │   │   └── str_report.py
      │   ├── schemas/
      │   │   ├── customer.py
      │   │   ├── transaction.py
      │   │   └── alert.py
      │   ├── services/
      │   │   ├── str_detection/
      │   │   │   ├── langgraph_workflow.py
      │   │   │   ├── rule_engine.py
      │   │   │   └── risk_scorer.py
      │   │   ├── customer_service.py
      │   │   ├── transaction_service.py
      │   │   └── alert_service.py
      │   ├── db/
      │   │   ├── base.py
      │   │   ├── session.py
      │   │   └── init_db.py
      │   └── utils/
      │       ├── logger.py
      │       └── helpers.py
      ├── alembic/
      ├── tests/
      ├── requirements.txt
      ├── Dockerfile
      └── docker-compose.yml

- [ ] Create frontend project structure (React TypeScript)
      str-detection-frontend/
      ├── src/
      │   ├── components/
      │   │   ├── customers/
      │   │   ├── transactions/
      │   │   ├── alerts/
      │   │   ├── reports/
      │   │   ├── dashboard/
      │   │   └── common/
      │   ├── pages/
      │   │   ├── Customers.tsx
      │   │   ├── Alerts.tsx
      │   │   ├── STRReports.tsx
      │   │   ├── Dashboard.tsx
      │   │   └── Login.tsx
      │   ├── services/
      │   │   ├── api.ts
      │   │   ├── customerService.ts
      │   │   ├── alertService.ts
      │   │   └── authService.ts
      │   ├── store/
      │   │   ├── slices/
      │   │   │   ├── authSlice.ts
      │   │   │   ├── customerSlice.ts
      │   │   │   └── alertSlice.ts
      │   │   └── store.ts
      │   ├── types/
      │   │   ├── customer.ts
      │   │   ├── transaction.ts
      │   │   └── alert.ts
      │   ├── utils/
      │   │   ├── constants.ts
      │   │   └── helpers.ts
      │   ├── hooks/
      │   ├── App.tsx
      │   └── main.tsx
      ├── public/
      ├── package.json
      ├── tsconfig.json
      ├── vite.config.ts
      └── Dockerfile
```

### 1.3 Database Setup

```sql
- [ ] Install PostgreSQL extensions
      -- Enable extensions
      CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
      CREATE EXTENSION IF NOT EXISTS "pg_trgm";  -- For fuzzy search
      CREATE EXTENSION IF NOT EXISTS "btree_gin"; -- For indexing
      
- [ ] Create database and users
      CREATE DATABASE str_detection_db;
      CREATE USER str_app_user WITH PASSWORD 'secure_password';
      GRANT ALL PRIVILEGES ON DATABASE str_detection_db TO str_app_user;

- [ ] Set up database connection pooling (pgBouncer)
- [ ] Configure PostgreSQL for optimal performance
      shared_buffers = 4GB
      effective_cache_size = 12GB
      maintenance_work_mem = 1GB
      checkpoint_completion_target = 0.9
      wal_buffers = 16MB
      default_statistics_target = 100
      random_page_cost = 1.1
      effective_io_concurrency = 200
      work_mem = 20MB
```

### 1.4 Infrastructure as Code

```bash
- [ ] Set up Docker Compose for local development
- [ ] Create Dockerfile for backend (multi-stage build)
- [ ] Create Dockerfile for frontend (nginx serving)
- [ ] Set up Terraform/CloudFormation (if using cloud)
- [ ] Configure CI/CD pipeline (GitHub Actions/GitLab CI)
```
