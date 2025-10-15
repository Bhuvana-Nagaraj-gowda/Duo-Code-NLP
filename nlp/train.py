import argparse, json, pathlib
from transformers import AutoTokenizer, TrainingArguments, Trainer, AutoModelForSequenceClassification
import numpy as np
from sklearn.metrics import f1_score
from nlp.data import load_tweeteval

def compute_metrics(eval_pred):
    logits, labels = eval_pred
    preds = np.argmax(logits, axis=-1)
    return {"f1_macro": f1_score(labels, preds, average="macro")}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", default="sentiment", choices=["sentiment", "sarcasm_detection"])
    ap.add_argument("--model", default="distilbert-base-uncased")
    ap.add_argument("--epochs", type=int, default=1)
    ap.add_argument("--limit", type=int, default=1000, help="limit train set for quick runs")
    args = ap.parse_args()

    ds = load_tweeteval(args.task)
    num_labels = len(set(ds["train"]["label"]))

    tok = AutoTokenizer.from_pretrained(args.model)

    def tok_fn(batch):
        return tok(batch["text"], truncation=True, padding="max_length", max_length=128)

    ds_enc = ds.map(tok_fn, batched=True)
    if args.limit:
        ds_enc["train"] = ds_enc["train"].select(range(min(args.limit, len(ds_enc["train']))))

    model = AutoModelForSequenceClassification.from_pretrained(args.model, num_labels=num_labels)

    training_args = TrainingArguments(
        output_dir="artifacts/hf_out",
        per_device_train_batch_size=16,
        per_device_eval_batch_size=32,
        do_train=True,
        do_eval=True,
        num_train_epochs=args.epochs,
        logging_steps=10,
        evaluation_strategy="epoch",
        save_strategy="no",
        report_to=[],
    )
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=ds_enc["train"],
        eval_dataset=ds_enc["validation"],
        tokenizer=tok,
        compute_metrics=compute_metrics,
    )
    trainer.train()
    metrics = trainer.evaluate()
    pathlib.Path("artifacts").mkdir(parents=True, exist_ok=True)
    pathlib.Path("artifacts/metrics.json").write_text(json.dumps(metrics, indent=2))
    print("[INFO] Metrics:", metrics)

if __name__ == "__main__":
    main()
