# Development Log and Voice Bot Improvements

This document details the key improvements, fixes, and architectural changes implemented in this repository to optimize the outbound voice bot testing harness.

## 1. Bland.ai Integration for Cost Efficiency
- Platform Swap: Shifted the outbound caller infrastructure from Vapi to Bland.ai.
- Cost Savings: Lowered calling costs to a flat $0./minute compared to Vapi's stacked model fee + $0.05/min platform surcharge.

## 2. Conversational Flow and Interface Adjustments
- Wait-For-Greeting Activation: Configured wait_for_greeting: true in API request payloads. Our patient agent now sits silently until the target clinical line initiates its welcome recording.
- Dynamic Response Overrides: Removed the static first_sentence payload. The patient bot now responds to the clinic bot's greeting using the LLM model, avoiding unnatural, overlapping interruptions at the start of the call.
- Bland.ai Queue Observability: Resolved console feedback issues where calls in queue returned Status: None. Implemented descriptive polling prints to show queue and active status.

## 3. Execution Optimization and Speedups
- Faster Polling Cycle: Increased completion check frequency from every 15 seconds to every 5 seconds.
- Call Duration Guardrails: Configured max_duration: 6 (6 minutes) in the API payloads, ensuring that rambling or stuck test cases automatically terminate.

