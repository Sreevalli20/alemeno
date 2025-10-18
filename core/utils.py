from math import pow
def calculate_emi(P, annual_rate, N):
    R = annual_rate / 12.0 / 100.0
    if R == 0:
        return P / N
    emi = (P * R * pow(1+R, N)) / (pow(1+R, N) - 1)
    return emi
def compute_credit_score(customer):
    loans = customer.loans.all()
    if customer.current_debt > customer.approved_limit:
        return 0
    score = 50
    score += sum(min(10, l.emis_paid_on_time) for l in loans)
    score -= len(loans) * 3
    return max(0, min(100, score))
