from datasets import load_dataset

def load_tweeteval(task: str = "sentiment"):
    """task: "sentiment" or "sarcasm_detection" (mapped to tweet_eval/irony)."""
    subset = "irony" if task == "sarcasm_detection" else "sentiment"
    ds = load_dataset("tweet_eval", subset)
    return ds
