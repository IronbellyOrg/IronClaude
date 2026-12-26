"""Text output of the shelf."""

EMPTY = "no loans"


def format_loan(loan):
    """Return one line for a loan: title, borrower and due date."""
    return f"{loan['title']} | {loan['borrower']} | due {loan['due']}"


def format_list(loans):
    """Return the lines of a list of loans, or one line saying the shelf is empty."""
    if not loans:
        return [EMPTY]
    return [format_loan(loan) for loan in loans]


def format_fee(fee):
    """Return a fee with two decimals, as in 1.50."""
    return f"{fee:.2f}"
