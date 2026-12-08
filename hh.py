
def calculate_score(user_question, dataset_question):

    stopwords = {
        "what", "is", "the", "a", "an", "of",
        "in", "to", "and", "for", "does", "do",
        "define", "explain", "tell", "me", "about"
    }

    user_words = set(clean_text(user_question).split()) - stopwords

    dataset_words = set(clean_text(dataset_question).split()) - stopwords

    if not user_words or not dataset_words:
        return 0

    common = user_words.intersection(dataset_words)

    # Percentage of meaningful question words matched
    coverage = len(common) / len(user_words)

    # Similarity between complete questions
    similarity = difflib.SequenceMatcher(
        None,
        clean_text(user_question),
        clean_text(dataset_question)
    ).ratio()

    return (coverage * 0.8) + (similarity * 0.2)


def get_best_answer(
    user_question,
    data,
    answer_type="short",
    subject="science"
):

    answer_type = answer_type.lower().strip()
    subject = subject.lower().strip()

    filtered_data = [
        item for item in data
        if item["subject"] == subject
        and item["type"] == answer_type
    ]

    if not filtered_data:
        return "No answers available for this selection.", None

    best_item = None
    best_score = 0

    for item in filtered_data:

        score = calculate_score(
            user_question,
            item["question"]
        )

        if score > best_score:
            best_score = score
            best_item = item

    # Reject irrelevant matches
    if best_item is None or best_score < 0.55:

        return (
            "I couldn't find a relevant answer in my knowledge "
            "database. Please try another question or topic.",
            None
        )

    return best_item["answer"], best_item["question"]
