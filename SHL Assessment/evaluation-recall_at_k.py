def recall_at_k(predicted, relevant, k=10):
    return len(set(predicted[:k]) & set(relevant)) / len(relevant)
