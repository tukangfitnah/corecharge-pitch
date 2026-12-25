# Intent: write the sponsor-returned pitch exchange verbatim, deterministically.
import os

EXCHANGE = """CoreCharge. I track every refundable core deposit on an auto shop's parts invoices and send a weekly shelf pull-list before each supplier's return window closes.
Price: $49/month per shop plus 10% of core credits recovered; first 90 days of invoices audited free
The Investor, 71 out of 100 so far: Do the supplier return windows show up on the invoices themselves, or does your shop have to look them up by hand?
I answered: Both, split cleanly: the core deposit is printed on the invoice, the return window lives in each supplier's terms. I encode those terms once per supplier — 30, 60 or 90 days — then each deadline is invoice date plus window, closed only by a matching credit memo. A supplier whose terms I have not read is flagged 'window unknown', never guessed, and its cores go on the first pull-list to ask about.
The Investor, 84 out of 100: You flagged the unknown windows instead of guessing, which is the habit a parts cage actually needs."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCHANGE + "\n")


if __name__ == "__main__":
    main()
