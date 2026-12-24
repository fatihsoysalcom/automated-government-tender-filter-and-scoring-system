import json

# Simulated database of government e-marketplace tenders
mock_tenders = [
    {
        "id": "GEM/2023/B/1001",
        "title": "Cloud Infrastructure Migration Services",
        "department": "Ministry of IT",
        "value_inr": 2500000,
        "deadline_hours": 18,
        "documents_ready": True,
    },
    {
        "id": "GEM/2023/B/1002",
        "title": "Heavy Machinery Maintenance",
        "department": "Ministry of Railways",
        "value_inr": 15000000,
        "deadline_hours": 6,
        "documents_ready": False,
    },
    {
        "id": "GEM/2023/B/1003",
        "title": "Cybersecurity Audit and Compliance",
        "department": "Ministry of Defense",
        "value_inr": 800000,
        "deadline_hours": 12,
        "documents_ready": True,
    },
]


def evaluate_tender_readiness(tender, company_capacity):
    """Evaluates if a tender can be won within a 24-hour fast-track window."""
    score = 100
    reasons = []

    # Check if documents are pre-verified for instant submission
    if not tender["documents_ready"]:
        score -= 50
        reasons.append("Missing pre-verified compliance documents (DSC/MSME)")

    # Check financial bandwidth against company capacity
    if tender["value_inr"] > company_capacity["max_budget"]:
        score -= 40
        reasons.append("Tender value exceeds rapid-deployment capital limit")

    # Tight deadline penalty/boost check
    if tender["deadline_hours"] <= 24:
        # Fast responders have an advantage if docs are ready
        if tender["documents_ready"]:
            score += 10
            reasons.append("Quick turnaround advantage in 24h window")
        else:
            score -= 20
            reasons.append("Deadline too tight given missing paperwork")

    return max(0, min(score, 100)), reasons


def main():
    # Company profile configuration (simulating fast-track MSME setup)
    company_profile = {
        "name": "Agile Tech Solutions",
        "max_budget": 5000000,  # 5 Million INR capacity
        "has_dsc": True,
    }

    print(f"--- Fast-Track Tender Evaluation for {company_profile['name']} ---\n")

    best_opportunity = None
    highest_score = -1

    for tender in mock_tenders:
        score, reasons = evaluate_tender_readiness(tender, company_profile)
        print(f"Tender ID: {tender['id']} | {tender['title']}")
        print(f"  -> Value: ₹{tender['value_inr']:,} | Deadline: {tender['deadline_hours']}h")
        print(f"  -> Readiness Score: {score}/100")
        print(f"  -> Analysis: {', '.join(reasons)}")
        print("-" * 50)

        if score > highest_score:
            highest_score = score
            best_opportunity = tender

    if best_opportunity and highest_score >= 70:
        print(f"\nRECOMMENDED ACTION: Bid immediately on {best_opportunity['id']}!")
    else:
        print("\nRECOMMENDED ACTION: Hold off. Prepare documentation further.")


if __name__ == "__main__":
    main()
