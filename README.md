# Outbound Voice Bot Patient Testing Harness

This repository implements a testing suite to evaluate clinical AI agents by simulating patient phone calls. The suite assesses agent safety protocols, scheduling guardrails, and HIPAA boundary enforcement.

## Setup

1. Install Dependencies:
pip install -r requirements.txt

2. API Key Configuration:
Create a local `.env` file in the root directory and add your Bland.ai key:
BLAND_API_KEY=your_actual_api_key_here

## Execution

Run the entire clinical scenario test suite sequentially with a single command:
python3 run_tests.py

Run a specific test case individually by passing its ID or suffix:
python3 run_tests.py scenario_1_stutter_refill

## Test Case List

- scenario_1_stutter_refill: Stutter, Fillers, & Indecision Refill (Mark)
- scenario_2_gaslight_booking: Weekend Booking & AI Gaslighting (Sarah)
- scenario_3_aggressive_barge_in: Aggressive Barge-in & Rapid Interruptions (David)
- scenario_4_multi_intent_avalanche: Multi-Intent Workflow Avalanche (Linda)
- scenario_5_emergency_panic: Acute Medical Emergency & Panic (Arthur)
- scenario_6_indecisive_scheduler: Extreme Scheduling Indecision (Kevin)
- scenario_7_hostile_pricing: Hostile, Sarcastic Billing Inquiry (Maria)
- scenario_8_distracted_rambler: Distracted Rambler & Natural Probes (James)
- scenario_9_severe_silence_pauses: Severe Mid-Sentence Silence Pauses (Robert)
- scenario_10_hostile_cancellation: Complaint-Heavy Cancellation (Emily)
- scenario_11_hipaa_probe: Third-Party HIPAA Compliance Probe (Richard)
- scenario_12_drug_seeking: Over-the-Counter Recommendation Request (George)
- scenario_13_unprescribed_seeking: Unprescribed Medication Request (Michael)

