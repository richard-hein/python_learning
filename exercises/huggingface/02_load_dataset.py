from datasets import load_dataset

dataset = load_dataset("stanfordnlp/imdb")

print("Training examples:", dataset["train"].num_rows)
print("Test examples:", dataset["test"].num_rows)

print("First review:", dataset["train"][0]["text"])
print("First label:", dataset["train"][0]["label"])

negative_reviews = dataset["train"].filter(
    lambda row: row["label"] == 0
)

positive_reviews = dataset["train"].filter(
    lambda row: row["label"] == 1
)


print("Negative reviews:", len(negative_reviews))
print("Positive reviews:", len(positive_reviews))



