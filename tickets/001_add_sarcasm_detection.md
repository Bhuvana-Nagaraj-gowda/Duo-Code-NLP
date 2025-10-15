# Ticket: Add sarcasm detection to the existing sentiment system

We need to support **sarcasm**/irony detection in our classifier.
Requirements:
- Train a sarcasm/irony classifier using TweetEval.
- Provide CLI to run training and dump `artifacts/metrics.json`.
- Macro-F1 on validation should be at least **0.60** for a short demo run.
