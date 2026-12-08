
import csv
import os
import re
import difflib
from functools import lru_cache

# =====================================================
# 1. LOAD DATASET
# =====================================================

def load_data():

    file_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "q.csv"
    )

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    data = []

    with open(
        file_path,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        reader = csv.DictReader(file)

        required_columns = {
            "question", "answer", "type", "subject"
        }

        if not reader.fieldnames or not required_columns.issubset(
            set(reader.fieldnames)
        ):
            raise ValueError(
                "Invalid CSV headers. Required: "
                "question, answer, type, subject"
            )

        for row in reader:

            if not row.get("question") or not row.get("answer"):
                continue

            data.append({
                "question": row["question"].strip(),
                "answer": row["answer"].strip(),
                "type": row["type"].strip().lower(),
                "subject": row["subject"].strip().lower()
            })

    if not data:
        raise ValueError("Your dataset is empty.")

    return data

# =====================================================
# 2. TEXT CLEANING
# =====================================================

def clean_text(text):

    text = str(text).lower()

    text = re.sub(r"[^a-z0-9\s]", " ", text)

    text = re.sub(r"\s+", " ", text)

    return text.strip()

# =====================================================
# 3. BUILD VOCABULARY
# =====================================================

def build_vocab(data):

    vocab = set()

    for item in data:

        question = clean_text(item["question"])

        for word in question.split():

            vocab.add(word)

    return vocab

# =====================================================
# 4. AUTO SPELL CORRECTION
# =====================================================

def auto_correct(sentence, vocab):

    words = clean_text(sentence).split()

    corrected = []

    for word in words:

        if word in vocab:
            corrected.append(word)
            continue

        matches = difflib.get_close_matches(
            word,
            vocab,
            n=1,
            cutoff=0.80
        )

        if matches:
            corrected.append(matches[0])
        else:
            corrected.append(word)

    return " ".join(corrected)

# =====================================================
# 5. QUESTION SIMILARITY
# =====================================================

def calculate_score(user_question, dataset_question):

    user_clean = clean_text(user_question)

    dataset_clean = clean_text(dataset_question)

    if not user_clean or not dataset_clean:
        return 0

    if user_clean == dataset_clean:
        return 100

    user_words = set(user_clean.split())

    dataset_words = set(dataset_clean.split())

    common_words = user_words.intersection(dataset_words)

    score = len(common_words) * 2

    if user_clean in dataset_clean or dataset_clean in user_clean:
        score += 10

    similarity = difflib.SequenceMatcher(
        None,
        user_clean,
        dataset_clean
    ).ratio()

    score += similarity * 5

    return score

# =====================================================
# 6. FIND BEST ANSWER
# =====================================================

def get_best_answer(
    user_question,
    data,
    answer_type="short",
    subject="science"
):

    answer_type = str(answer_type).strip().lower()

    subject = str(subject).strip().lower()

    user_question = clean_text(user_question)

    if not user_question:
        return "Please enter a valid question.", "No match"

    # Filter by subject

    subject_data = [
        item for item in data
        if item["subject"] == subject
    ]

    if not subject_data:

        return (
            f"No questions available for {subject}.",
            "No match"
        )

    # Filter by requested answer type

    filtered_data = [
        item for item in subject_data
        if item["type"] == answer_type
    ]

    if not filtered_data:

        return (
            f"No {answer_type} answers available.",
            "No match"
        )

    # Find best matching question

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

    # Minimum matching threshold

    if best_item is None or best_score < 3:

        return (
            "Sorry, I couldn't find a matching answer. "
            "Try rephrasing your question.",
            "No match"
        )

    # Return correct answer

    answer = best_item["answer"]

    matched_question = best_item["question"]

    return answer, matched_question
