import numpy as np
from difflib import SequenceMatcher

from app.question_sets import psychometric_sets


def detect_question_set(input_questions):

    set_scores = {}

    for set_name, set_data in psychometric_sets.items():

        official_questions = [

            q["question"].lower().strip()

            for q in set_data["questions"].values()
        ]

        similarity_scores = []

        for user_q in input_questions:

            user_q = str(user_q).lower().strip()

            best_match = max([

                SequenceMatcher(
                    None,
                    user_q,
                    official_q
                ).ratio()

                for official_q in official_questions
            ])

            similarity_scores.append(best_match)

        avg_similarity = np.mean(similarity_scores)

        set_scores[set_name] = avg_similarity

    best_set = max(
        set_scores,
        key=set_scores.get
    )

    return best_set, set_scores