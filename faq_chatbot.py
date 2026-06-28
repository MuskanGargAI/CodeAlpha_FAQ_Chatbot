import json
import nltk
import string

from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('punkt')
nltk.download('punkt_tab')

with open('faqs.json', 'r') as file:
    faqs = json.load(file)

questions = [faq['question'] for faq in faqs]
answers = [faq['answer'] for faq in faqs]

def preprocess(text):
    text = text.lower()

    tokens = word_tokenize(text)

    tokens = [
        word for word in tokens
        if word not in string.punctuation
    ]

    return " ".join(tokens)

processed_questions = [
    preprocess(q)
    for q in questions
]

vectorizer = TfidfVectorizer()

faq_vectors = vectorizer.fit_transform(
    processed_questions
)

def get_response(user_question):

    user_question = preprocess(user_question)

    user_vector = vectorizer.transform(
        [user_question]
    )

    similarity = cosine_similarity(
        user_vector,
        faq_vectors
    )

    best_match = similarity.argmax()

    score = similarity[0][best_match]

    if score > 0.3:
        return answers[best_match]

    return "Sorry, I couldn't find an answer."

if __name__ == "__main__":

    print("FAQ Chatbot Started")
    print("Type exit to stop")

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            break

        response = get_response(
            user_input
        )

        print("Bot:", response)