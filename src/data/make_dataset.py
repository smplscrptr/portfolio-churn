import numpy as np
import pandas as pd
from faker import Faker

fake = Faker()

def generate_customer_data(n_customers: int = 200000, seed: int = 42) -> pd.DataFrame:
    np.random.seed(seed)
    Faker.seed(seed)

    customer_ids = [fake.uuid4() for _ in range(n_customers)]
    ages = np.random.randint(18, 80, size=n_customers)
    genders = np.random.choice(["Male", "Female", "Other"], size=n_customers, p=[0.48, 0.48, 0.04])
    regions = np.random.choice(["North America", "Europe", "Asia", "South America"], size=n_customers)
    subscription_type = np.random.choice(["Basic", "Standard", "Premium"], size=n_customers)
    monthly_fee = [10 if s == "Basic" else 20 if s == "Standard" else 35 for s in subscription_type]
    last_login_days = np.random.randint(0, 60, size=n_customers)
    avg_session_length = np.random.exponential(scale=30, size=n_customers).astype(int)
    support_tickets = np.random.poisson(0.3, size=n_customers)
    referrals = np.random.poisson(0.1, size=n_customers)
    content_watched = np.random.gamma(shape=2, scale=10, size=n_customers)
    discount_used = np.random.choice([0, 1], size=n_customers, p=[0.7, 0.3])
    payment_method = np.random.choice(["Credit Card", "Debit Card", "Paypal"])
    late_payments = np.random.poisson(0.2, size=n_customers)

    churn_prob = (
        0.2
        + 0.3 * (last_login_days > 30)
        + 0.25 * (late_payments > 2)
        + 0.15 * (support_tickets > 2)
        - 0.2 * (subscription_type == "Premium")
        - 0.15 * (avg_session_length > 40)
    )

    churn_prob = np.clip(churn_prob, 0, 1)
    churn = np.random.binomial(1, churn_prob)
    df = pd.DataFrame({
        "customer_id": customer_ids,
        "age": ages,
        "gender": genders,
        "region": regions,
        "subscription_type": subscription_type,
        "monthly_fee": monthly_fee,
        "last_login_days": last_login_days,
        "avg_session_length": avg_session_length,
        "support_tickets": support_tickets,
        "referrals": referrals,
        "content_watched": content_watched,
        "discount_used": discount_used,
        "payment_method": payment_method,
        "late_payments": late_payments,
        "churn": churn
    })

    return df

if __name__ == "__main__":
    df = generate_customer_data(200000)
    df.to_csv("data/raw/churn_customers.csv", index=False)
    print("Data generated at data/raw/churn_customers.csv")
