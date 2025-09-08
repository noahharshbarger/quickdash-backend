from typing import List
from .models import Metric

def generate_alerts(metrics: List[Metric]) -> List[str]:
    """
    Generate alerts based on metric thresholds.
    """
    alerts = []

    for m in metrics:
        # Sales alert
        if m.metric_name.lower() == "sales" and m.value < 20:
            alerts.append(f"ALERT: {m.business.name} sales are very low ({m.value}). Immediate action recommended.")

        # Inventory alert
        if m.metric_name.lower() == "inventory" and m.value < 5:
            alerts.append(f"ALERT: {m.business.name} inventory is critically low ({m.value}). Restock urgently.")

        # Customer follow-up alert
        if m.metric_name.lower() == "customer_followups" and m.value < 2:
            alerts.append(f"ALERT: {m.business.name} custoemr follow-ups are extremely low ({m.value}). Contact customers soon.")

    return alerts

def suggest_leads(metrics: List[Metric]) -> List[str]:
    """
    Simple leads suggestion logic: highlight potential customer segments or areas.
    """
    leads = []

    # Example rules
    for m in metrics:
        if m.metric_name.lower() == "sales" and m.value < 50:
            leads.append("Consider targeting local small businesses for promotions.")
        if m.metric_name.lower() == "customer_followups" and m.value < 5:
            leads.append("Reach out to previous customers for repeat business.")
    
    if not leads:
        leads.append("No immediate lead suggestions. Keep monitoring metrics.")

    return leads