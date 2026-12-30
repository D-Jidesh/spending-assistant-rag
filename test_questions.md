# Test questions for your RAG project (use on Thu 31 Dec)

How to use this: ask each question to your RAG app. For each one, write down:
1. Did the answer match the expected answer? (yes or no)
2. Did it show the right source file? (yes or no)
Count the yes answers. That is your score. Re-run after every change.

The last 2 questions are NOT in the documents. The correct reply is "I could not find that in the documents". If the app invents an answer, that is hallucination, and it is a bug to fix.

| # | Question | Expected answer | Source file |
| --- | --- | --- | --- |
| 1 | What is the minimum average balance for a savings account in a metro branch? | Rs 5,000 | savings_account_faq.md |
| 2 | What interest do I earn on a savings balance above Rs 1 lakh? | 3.5% per year (3.0% on the part up to Rs 1 lakh) | savings_account_faq.md |
| 3 | How many free ATM transactions do I get at other banks' ATMs in a metro city? | 3 per month | savings_account_faq.md |
| 4 | What is the annual fee of the Gold credit card and when is it waived? | Rs 1,500 plus GST, waived at Rs 1,50,000 annual spend | credit_card_faq.md |
| 5 | What interest is charged on unpaid credit card balances? | 3.6% per month (43.2% per year) | credit_card_faq.md |
| 6 | What is the late payment fee if my outstanding is Rs 8,000? | Rs 750 | credit_card_faq.md |
| 7 | What minimum monthly income do I need for a personal loan? | Rs 25,000 | personal_loan_faq.md |
| 8 | What is the personal loan processing fee? | 1.5% of the loan amount plus GST | personal_loan_faq.md |
| 9 | What is the EMI on Rs 5,00,000 at 12% for 36 months? | About Rs 16,607 | personal_loan_faq.md |
| 10 | What is the UPI daily limit? | Rs 1,00,000 and at most 20 transactions per day | upi_and_digital_payments_faq.md |
| 11 | How long does a failed UPI payment take to be reversed? | Within 5 working days | upi_and_digital_payments_faq.md |
| 12 | If I report a fraud on the 5th working day, what is my liability? | Limited to Rs 10,000 per transaction | fraud_and_security_faq.md |
| 13 | What is the charge when a cheque is returned for insufficient funds? | Rs 500 | fees_and_charges.md |
| 14 | What is the interest rate on fixed deposits? | NOT IN DOCUMENTS: should say it could not find this | none |
| 15 | How do I apply for a home loan? | NOT IN DOCUMENTS: should say it could not find this | none |

Score card (fill in):

- Correct answers: __ / 13
- Correct sources: __ / 13
- Correct "not found" replies: __ / 2
