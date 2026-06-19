import streamlit as st
import json
from datetime import datetime, timedelta

st.set_page_config(page_title="IncidentMind Commander", layout="wide")

st.title("🚨 IncidentMind - AI Incident Commander")
st.write("Simulated incident response engine for IT operations (offline mode)")

# Inputs
incident_title = st.text_input("Incident Title", "API Latency Spike in Checkout Service")

severity = st.selectbox("Select Severity", ["SEV1", "SEV2", "SEV3", "SEV4"])

services = st.text_area(
    "Affected Services (comma separated)",
    "checkout-service, auth-service, payment-gateway"
)

deploy_change = st.text_input(
    "Recent Deployment / Change (last 72h)",
    "Deployed checkout-service v2.3.1 with caching update"
)

if st.button("Run Incident Analysis"):

    service_list = [s.strip() for s in services.split(",") if s.strip()]

    timeline = [
        f"T-72h: Baseline system performance normal",
        f"T-24h: Deployment detected → {deploy_change}",
        "T-6h: Latency increase observed in API response times",
        "T-2h: Error rate spikes in checkout service",
        "T-30m: Alert triggered for SLA breach risk",
        "Now: Incident declared"
    ]

    root_cause = {
        "hypothesis": "Recent deployment introduced inefficient caching logic causing DB saturation",
        "confidence": 78
    }

    alternatives = [
        "Database connection pool exhaustion due to traffic surge",
        "Third-party payment API latency degradation",
        "Memory leak in auth-service leading to cascading slowdown"
    ]

    blast_radius = {
        "affected_services": service_list,
        "impacted_users": "Approx. 35–60% of active checkout users",
        "sla_breach_risk": "High",
        "estimated_revenue_loss_per_minute": "$1,200 - $2,500"
    }

    mitigation = [
        "1. Rollback checkout-service to last stable version immediately",
        "2. Disable new caching layer via feature flag",
        "3. Scale database read replicas",
        "4. Enable request rate limiting for checkout endpoints",
        "5. Monitor error rate and latency dashboards in real time"
    ]

    stakeholder_communication = {
        "engineers": "High latency detected in checkout-service post-deployment. Rolling back and isolating caching layer. Investigating DB saturation.",
        "management": "Checkout service degradation is impacting customer transactions. Mitigation in progress with rollback and scaling actions underway.",
        "customers": "We are currently experiencing intermittent checkout delays. Our team is actively working to restore full service. No data has been lost."
    }

    post_mortem = {
        "5_why_analysis": [
            "Why did checkout fail? → API latency increased",
            "Why increased latency? → DB overload",
            "Why DB overload? → inefficient caching update",
            "Why caching issue? → insufficient load testing",
            "Why not detected earlier? → missing staging simulation coverage"
        ],
        "action_items": [
            "Improve load testing pipeline (Owner: Backend Team, Due: 7 days)",
            "Add feature flag safeguards (Owner: Platform Team, Due: 5 days)",
            "Enhance DB monitoring alerts (Owner: SRE Team, Due: 3 days)"
        ]
    }

    output = {
        "incident_title": incident_title,
        "severity": severity,
        "causal_timeline": timeline,
        "root_cause": root_cause,
        "alternative_hypotheses": alternatives,
        "blast_radius": blast_radius,
        "mitigation_playbook": mitigation,
        "stakeholder_updates": stakeholder_communication,
        "post_mortem": post_mortem,
        "generated_at": datetime.utcnow().isoformat() + "Z"
    }

    st.subheader("📊 Incident Analysis Output")
    st.json(output)

    st.success("Incident analysis completed (simulated autonomous commander).")