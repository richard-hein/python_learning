from transformers import pipeline , AutoConfig

MODEL_NAME = "distilbert/distilbert-base-uncased-finetuned-sst-2-english"




config = AutoConfig.from_pretrained(MODEL_NAME)

print("Model architecture:", config.architectures)
print("Number of labels:", config.num_labels)
print("Labels:", config.id2label)


# pipeline() provides a high-level interface for common AI tasks.
classifier = pipeline(
    task="sentiment-analysis",
    model=MODEL_NAME,
    revision="714eb0f" # model version
)

# Batch inference: you can pass a list of texts to the classifier for batch processing.
texts = [
    "I love learning Python",
    "This application is very frustrating.",
    "The weather is okay today"
]

results= classifier(texts)

for text, result in zip(texts, results):
    print(f"\nInput: {text}")
    print(f"Prediction: {result['label']}")
    print(f"Confidence score: {result['score']:.4f}")
    
