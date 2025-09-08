from typing import List
from .models import Metric
from datetime import datetime

def generate_insights(metrics: List[Metric]) -> List [str]:
    """
    Generate actionable insights based on a list of metrics.
    This is a simple rules-based system for MVP purposes.
    """

    insights = []

    if not metrics:
        insights.append("No metrics found. Please add metrics to generate insights.")
        return insights

    # Aggregate metrics by type
    metric_sums = {}
    metric_counts = {}
    for m in metrics:
        metric_sums[m.metric_name] = metric_sums.get(m.metric_name, 0) + m.value
        metric_counts[m.metric_name] = metric_counts.get(m.metric_name, 0) + 1

    # Example insight rules
    for metric_name, total in metric_sums.items():
        avg = total / metric_counts[metric_name]

        if metric_name.lower() == "sales" and avg < 50:
            insights.append(f"Average sales are low ({avg:.1f}). Consider a local promotion or discount.")
        elif metric_name.lower() == "inventory" and avg < 10:
            insights.append(f"Inventory for {metric_name} is low ({avg:.1f}). Consider restocking soon.")
        elif metric_name.lower() == "customer_followups" and avg < 5:
            insights.append("Customer follow-ups are low. Consider sending emails or reaching out personally.")
    
    # Example generic insight
    insights.append("Review your recent metrics weekly to track trends and spot issues early.")

    return insights