import yaml


def max_discount():
    with open("rules/discount.yaml") as f:
        return yaml.safe_load(f)["max_discount_pct"]


def allowed(requested_pct: float) -> bool:
    return requested_pct <= max_discount()


def promo_valid(expires, today):
    return today <= expires
