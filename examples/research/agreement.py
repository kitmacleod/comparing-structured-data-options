from sklearn.metrics import cohen_kappa_score

# One category per document, coded by a person and extracted by a model
human = ["ok", "ok", "suspect", "ok", "suspect", "ok", "ok", "suspect", "ok", "ok"]
model = ["ok", "ok", "suspect", "ok", "ok", "ok", "ok", "suspect", "ok", "ok"]

same = sum(h == m for h, m in zip(human, model))
print(f"Agreement: {same}/{len(human)}")
print(f"Cohen's kappa: {cohen_kappa_score(human, model):.2f}")
for i, (h, m) in enumerate(zip(human, model), start=1):
    if h != m:
        print(f"Document {i}: person said {h}, model said {m}")
