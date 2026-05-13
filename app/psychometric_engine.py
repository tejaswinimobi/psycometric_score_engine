import numpy as np
from collections import Counter

from app.question_sets import psychometric_sets
from app.trait_clusters import trait_clusters


def run_psychometric_assessment(
    set_name: str,
    user_responses: dict
):

    # =====================================================
    # VALIDATE SET
    # =====================================================

    if set_name not in psychometric_sets:

        raise ValueError(
            f"Invalid set_name '{set_name}'"
        )

    questions = psychometric_sets[set_name]["questions"]

    traits = trait_clusters[set_name]

    # =====================================================
    # VALIDATE RESPONSES
    # =====================================================

    if not isinstance(user_responses, dict):

        raise ValueError(
            "user_responses must be a dictionary"
        )

    user_scores = {}

    weighted_question_scores = {}

    # =====================================================
    # QUESTION SCORING
    # =====================================================

    for qid, response in user_responses.items():

        # Skip invalid question ids
        if qid not in questions:
            continue

        question_data = questions[qid]

        options = question_data["options"]

        # Validate response
        if response not in options:

            raise ValueError(
                f"Invalid response '{response}' for {qid}"
            )

        original_score = int(options[response])

        reverse_flag = bool(
            question_data.get(
                "reverse_scoring",
                False
            )
        )

        # Reverse scoring
        if reverse_flag:
            final_question_score = 6 - original_score
        else:
            final_question_score = original_score

        final_question_score = int(final_question_score)

        user_scores[qid] = final_question_score

        weight = float(question_data["weight"])

        weighted_score = round(
            final_question_score * weight,
            2
        )

        weighted_question_scores[qid] = {

            "question":
                question_data["question"],

            "trait":
                question_data["trait"],

            "response":
                response,

            "original_score":
                int(original_score),

            "final_score":
                int(final_question_score),

            "weight":
                float(weight),

            "weighted_score":
                float(weighted_score)
        }

    # =====================================================
    # HANDLE EMPTY RESPONSES
    # =====================================================

    if len(weighted_question_scores) == 0:

        raise ValueError(
            "No valid responses provided"
        )

    # =====================================================
    # WEIGHTED FINAL SCORE
    # =====================================================

    total_weighted_score = round(

        sum(
            x["weighted_score"]
            for x in weighted_question_scores.values()
        ),

        2
    )

    max_possible_weighted_score = round(

        sum(
            5 * float(q["weight"])
            for q in questions.values()
        ),

        2
    )

    weighted_final_score = round(

        (
            total_weighted_score
            / max_possible_weighted_score
        ) * 100,

        2
    )

    # =====================================================
    # TRAIT ANALYSIS
    # =====================================================

    trait_results = {}

    for trait, details in traits.items():

        trait_question_scores = [

            user_scores[q]

            for q in details["questions"]

            if q in user_scores
        ]

        # Handle missing trait responses
        if len(trait_question_scores) == 0:

            avg_score = 0.0

        else:

            avg_score = round(

                float(np.mean(trait_question_scores)),

                2
            )

        threshold = float(details["threshold"])

        flagged = bool(avg_score < threshold)

        trait_results[trait] = {

            "average_score":
                avg_score,

            "threshold":
                threshold,

            "flagged":
                flagged
        }

    # =====================================================
    # DISHONESTY DETECTION
    # =====================================================

    condition_1 = False

    if "Q11" in weighted_question_scores:

        if (
            weighted_question_scores["Q11"]["response"]
            == "Strongly agree"
        ):

            condition_1 = True

    core_traits = [

        "Intent_to_Pay",
        "Integrity",
        "Impulse_Control",
        "Responsibility"
    ]

    low_trait_count = sum(

        int(trait_results[t]["flagged"])

        for t in core_traits

        if t in trait_results
    )

    condition_2 = bool(low_trait_count >= 2)

    score_counts = Counter(user_scores.values())

    repetitive_flag = bool(

        max(score_counts.values()) >= 8
    )

    # =====================================================
    # INTERPRETATION
    # =====================================================

    if condition_1 and condition_2:

        dishonesty_risk = "95%"
        dishonesty_flag = True

        interpretation = (
            "High risk of faking good / dishonest response"
        )

    elif condition_1:

        dishonesty_risk = "75%"
        dishonesty_flag = False

        interpretation = (
            "Possible social desirability bias"
        )

    elif condition_2:

        dishonesty_risk = "60%"
        dishonesty_flag = False

        interpretation = (
            "Low credibility / disengaged respondent"
        )

    else:

        dishonesty_risk = "Low"
        dishonesty_flag = False

        interpretation = (
            "No major dishonesty indicators"
        )

    if repetitive_flag:

        interpretation += (
            " | Repetitive same-score response pattern detected"
        )

    # =====================================================
    # APPROVAL STATUS
    # =====================================================

    if weighted_final_score < 50:

        approval_status = "Reject"

    elif weighted_final_score < 65:

        approval_status = "Review"

    elif weighted_final_score < 75:

        approval_status = "Manual Review"

    elif weighted_final_score < 85:

        approval_status = "Approve Cautiously"

    else:

        approval_status = "Approve"

    # =====================================================
    # FINAL OUTPUT
    # =====================================================

    final_output = {

        "Question_Set":
            psychometric_sets[set_name]["set_name"],

        "Total_Weighted_Score":
            float(total_weighted_score),

        "Maximum_Possible_Weighted_Score":
            float(max_possible_weighted_score),

        "Weighted_Final_Score":
            float(weighted_final_score),

        "Approval_Status":
            approval_status,

        "Dishonesty_Flag":
            bool(dishonesty_flag),

        "Dishonesty_Risk":
            dishonesty_risk,

        "Interpretation":
            interpretation
    }

    # =====================================================
    # CONSOLE OUTPUT
    # =====================================================

    print("\n" + "=" * 60)
    print("FINAL RESULTS")
    print("=" * 60)

    for k, v in final_output.items():

        print(f"{k} : {v}")

    # =====================================================
    # API RESPONSE
    # =====================================================

    return {

        "final_output":
            final_output,

        "repetitive_pattern":
            bool(repetitive_flag),

        "trait_results":
            trait_results,

        "question_results":
            weighted_question_scores
    }