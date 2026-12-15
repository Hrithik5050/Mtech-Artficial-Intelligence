
def calculate_financial_ratios(
    revenue,
    previous_revenue,
    net_income,
    total_debt,
    equity
):

    revenue_growth = (
        (revenue - previous_revenue)
        / previous_revenue
    ) * 100 if previous_revenue else None

    profit_margin = (
        net_income / revenue
    ) * 100 if revenue else None

    debt_to_equity = (
        total_debt / equity
    ) if equity else None

    return {
        "Revenue Growth (%)": revenue_growth,
        "Net Profit Margin (%)": profit_margin,
        "Debt to Equity": debt_to_equity
    }
