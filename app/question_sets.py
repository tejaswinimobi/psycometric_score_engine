
# =========================================================
# QUESTION SET DEFINITIONS
# =========================================================

psychometric_sets = {

    # =====================================================
    # SET 1
    # =====================================================

    "set_1": {

        "set_name": "Financial Intent & Integrity",

        "questions": {

            "Q1": {
                "question": "How often do you stick to all your financial goals without fail?",
                "trait": "Intent_to_Pay",
                "weight": 1.5,
                "reverse_scoring": False,
                "options": {
                    "Always": 5,
                    "Most of the time": 4,
                    "Occasionally": 3,
                    "Rarely": 2,
                    "Never": 1
                }
            },

            "Q2": {
                "question": "Do you think it is okay to skip one payment if you are struggling?",
                "trait": "Intent_to_Pay",
                "weight": 2,
                "reverse_scoring": True,
                "options": {
                    "Strongly disagree": 5,
                    "Disagree": 4,
                    "Neither agree/disagree": 3,
                    "Agree": 2,
                    "Strongly agree": 1
                }
            },

            "Q3": {
                "question": "I ask for help when I need to manage my money better.",
                "trait": "Help_Seeking",
                "weight": 1,
                "reverse_scoring": False,
                "options": {
                    "Yes": 5,
                    "Sometimes": 4,
                    "Not usually": 3,
                    "Depends on the context": 2,
                    "No": 1
                }
            },

            "Q4": {
                "question": "Your monthly budget runs out faster than expected. How do you respond?",
                "trait": "Impulse_Control",
                "weight": 2,
                "reverse_scoring": False,
                "options": {
                    "Skip the payment": 1,
                    "Delay payments until next income": 2,
                    "Recalculate and hope next month is better": 3,
                    "Use credit or borrow to stay on track": 4,
                    "Cut back spending immediately": 5
                }
            },

            "Q5": {
                "question": "I believe it's important to stick to what I think is right, even if it means losing friends or money.",
                "trait": "Integrity",
                "weight": 1.5,
                "reverse_scoring": False,
                "options": {
                    "Never": 1,
                    "Seldom": 2,
                    "Sometimes": 3,
                    "Frequently": 4,
                    "Almost Always": 5
                }
            },

            "Q6": {
                "question": "You planned to start a new habit (e.g., exercise). A week in, you're tired. What happens?",
                "trait": "Impulse_Control",
                "weight": 1,
                "reverse_scoring": False,
                "options": {
                    "Push through and continue": 5,
                    "Push through occasionally": 4,
                    "Skip a day and return": 3,
                    "Start making excuses": 2,
                    "Drop it completely": 1
                }
            },

            "Q7": {
                "question": "I plan carefully and work hard with attention to detail.",
                "trait": "Intent_to_Pay",
                "weight": 2,
                "reverse_scoring": False,
                "options": {
                    "Strongly disagree": 1,
                    "Disagree": 2,
                    "Neither agree/disagree": 3,
                    "Agree": 4,
                    "Strongly agree": 5
                }
            },

            "Q8": {
                "question": "Sometimes I say I’ll repay a debt but delay it for reasons that aren’t urgent.",
                "trait": "Integrity",
                "weight": 2,
                "reverse_scoring": True,
                "options": {
                    "Strongly disagree": 5,
                    "Disagree": 4,
                    "Neither agree/disagree": 3,
                    "Agree": 2,
                    "Strongly agree": 1
                }
            },

            "Q9": {
                "question": "You get a boring but important task. What do you do?",
                "trait": "Responsibility",
                "weight": 1.5,
                "reverse_scoring": False,
                "options": {
                    "Finish it early to get it done": 5,
                    "Finish it with effort": 4,
                    "Do it last minute": 3,
                    "Do part of it and take breaks": 2,
                    "Avoid it if possible": 1
                }
            },

            "Q10": {
                "question": "I take my duties seriously and finish them on time.",
                "trait": "Responsibility",
                "weight": 2,
                "reverse_scoring": False,
                "options": {
                    "Strongly disagree": 1,
                    "Disagree": 2,
                    "Neither agree/disagree": 3,
                    "Agree": 4,
                    "Strongly agree": 5
                }
            },

            "Q11": {
                "question": "I have never made a financial mistake in my life.",
                "trait": "Dishonesty",
                "weight": 2,
                "reverse_scoring": True,
                "red_flag": True,
                "options": {
                    "Strongly disagree": 5,
                    "Disagree": 4,
                    "Neither agree/disagree": 3,
                    "Agree": 2,
                    "Strongly agree": 1
                }
            }
        }
    },


    # =====================================================
    # SET 2
    # =====================================================

    "set_2": {

        "set_name": "Financial Habits & Responsibility",

        "questions": {

            "Q1": {
                "question": "I plan carefully and work hard to reach my money goals.",
                "trait": "Intent_to_Pay",
                "weight": 2,
                "reverse_scoring": False,
                "options": {
                    "Strongly disagree": 1,
                    "Disagree": 2,
                    "Neither agree/disagree": 3,
                    "Agree": 4,
                    "Strongly agree": 5
                }
            },

            "Q2": {
                "question": "You decide to save $50 this month, but a big sale starts. What do you do?",
                "trait": "Impulse_Control",
                "weight": 2,
                "reverse_scoring": False,
                "options": {
                    "Skip the sale—goal comes first": 5,
                    "Limit spending, but save some": 4,
                    "Buy a few things and save what’s left": 3,
                    "Postpone saving until next month": 2,
                    "Blow the budget—deals don’t wait": 1
                }
            },

            "Q3": {
                "question": "I don’t usually set money aside regularly.",
                "trait": "Financial_Ability",
                "weight": 1.5,
                "reverse_scoring": True,
                "options": {
                    "Yes": 1,
                    "Sometimes": 2,
                    "Not usually": 3,
                    "Depends on the context": 4,
                    "No": 5
                }
            },

            "Q4": {
                "question": "If you don't have money, what do you do first?",
                "trait": "Problem_Solving",
                "weight": 2,
                "reverse_scoring": False,
                "options": {
                    "Wait to pay": 1,
                    "Pay partially": 2,
                    "Let it go—it’ll sort itself out": 3,
                    "Ask for help/make a plan": 4,
                    "Make a plan and act on it": 5
                }
            },

            "Q5": {
                "question": "A friend asks you to pay your share of a meal later. What do you usually do?",
                "trait": "Integrity",
                "weight": 1.5,
                "reverse_scoring": False,
                "options": {
                    "Pay immediately to avoid forgetting": 5,
                    "Try to remember and pay eventually": 4,
                    "Delay and pay when reminded": 3,
                    "Pay only if they insist": 2,
                    "Forget or avoid it": 1
                }
            },

            "Q6": {
                "question": "I always follow my saving plans and do not overspend.",
                "trait": "Impulse_Control",
                "weight": 2,
                "reverse_scoring": False,
                "options": {
                    "Always": 5,
                    "Almost Always": 4,
                    "Sometimes": 3,
                    "Rarely": 2,
                    "Never": 1
                }
            },

            "Q7": {
                "question": "I ask someone for advice when I struggle with money.",
                "trait": "Help_Seeking",
                "weight": 1,
                "reverse_scoring": False,
                "options": {
                    "Strongly disagree": 1,
                    "Disagree": 2,
                    "Neither agree/disagree": 3,
                    "Agree": 4,
                    "Strongly agree": 5
                }
            },

            "Q8": {
                "question": "You break something at a friend’s place by mistake. What do you do?",
                "trait": "Integrity",
                "weight": 2,
                "reverse_scoring": False,
                "options": {
                    "Admit it and offer to replace it": 5,
                    "Say sorry and offer partial help": 4,
                    "Wait and see if they notice": 3,
                    "Downplay it if they bring it up": 2,
                    "Leave quietly and hope it’s ignored": 1
                }
            },

            "Q9": {
                "question": "You forget to do a small but important task at work. What do you do?",
                "trait": "Responsibility",
                "weight": 2,
                "reverse_scoring": False,
                "options": {
                    "Fix it ASAP and inform someone": 5,
                    "Fix it ASAP": 4,
                    "Do it quietly, hope no one noticed": 3,
                    "Wait until someone asks": 2,
                    "Let it go—it wasn’t that important": 1
                }
            },

            "Q10": {
                "question": "I take my duties seriously and finish them on time.",
                "trait": "Responsibility",
                "weight": 2,
                "reverse_scoring": False,
                "options": {
                    "Strongly disagree": 1,
                    "Disagree": 2,
                    "Neither agree/disagree": 3,
                    "Agree": 4,
                    "Strongly agree": 5
                }
            },

            "Q11": {
                "question": "I have never forgotten a single task or made an error at work, no matter how small.",
                "trait": "Dishonesty",
                "weight": 2,
                "reverse_scoring": True,
                "red_flag": True,
                "options": {
                    "Strongly disagree": 5,
                    "Disagree": 4,
                    "Neither agree/disagree": 3,
                    "Agree": 2,
                    "Strongly agree": 1
                }
            }
        }
    },


    # =====================================================
    # SET 3
    # =====================================================

    "set_3": {

        "set_name": "Behavioral Commitment & Financial Planning",

        "questions": {

            "Q1": {
                "question": "I would describe my purchase decisions as:",
                "trait": "Impulse_Control",
                "weight": 1.5,
                "reverse_scoring": False,
                "options": {
                    "Spontaneous": 1,
                    "Influenced by others": 2,
                    "Depends on the situation": 3,
                    "Based on value for money": 4,
                    "Planned and thoughtful": 5
                }
            },

            "Q2": {
                "question": "Which of these statements best describes your attitude?",
                "trait": "Intent_to_Pay",
                "weight": 2,
                "reverse_scoring": False,
                "options": {
                    "I want this and will do what it takes to keep it": 5,
                    "I like it but might drop it if it gets hard": 3,
                    "I’m unsure if I even need it": 2,
                    "I didn’t think about this much before saying yes": 1,
                    "I’m doing it only because someone else asked me to": 0
                }
            },

            "Q3": {
                "question": "When considering a new product or service, I am most influenced by:",
                "trait": "Impulse_Control",
                "weight": 1.5,
                "reverse_scoring": False,
                "options": {
                    "Immediate need": 2,
                    "Long-term benefit": 5,
                    "Social influence": 1,
                    "Price point": 4,
                    "Reviews and opinions": 3
                }
            },

            "Q4": {
                "question": "You commit to helping a friend move on a weekend, but something fun comes up. What do you do?",
                "trait": "Integrity",
                "weight": 2,
                "reverse_scoring": False,
                "options": {
                    "Stick to your commitment": 5,
                    "Try to reschedule": 4,
                    "Make up an excuse": 2,
                    "Go to the fun thing anyway": 1
                }
            },

            "Q5": {
                "question": "How much of your income goes to paying bills?",
                "trait": "Financial_Planning",
                "weight": 1.5,
                "reverse_scoring": True,
                "options": {
                    "Most": 1,
                    "More than half": 2,
                    "Half": 3,
                    "Small part": 4,
                    "Very little": 5
                }
            },

            "Q6": {
                "question": "I don’t usually plan for unexpected expenses.",
                "trait": "Impulse_Control",
                "weight": 2,
                "reverse_scoring": True,
                "options": {
                    "No": 5,
                    "Probably not": 4,
                    "Maybe": 3,
                    "Yes, somewhat": 2,
                    "Yes, absolutely": 1
                }
            },

            "Q7": {
                "question": "You notice an automatic payment is due tomorrow, but your balance is low. What’s your move?",
                "trait": "Intent_to_Pay",
                "weight": 2,
                "reverse_scoring": False,
                "options": {
                    "Hope it goes through": 1,
                    "Borrow money to cover it": 2,
                    "Cancel or delay the payment": 3,
                    "Contact service provider to delay": 4,
                    "Transfer funds to cover it": 5
                }
            },

            "Q8": {
                "question": "Do you believe most people skip payments only because they’re irresponsible?",
                "trait": "Judgment_Empathy",
                "weight": 1,
                "reverse_scoring": True,
                "options": {
                    "Yes": 1,
                    "Sometimes": 2,
                    "Not usually": 3,
                    "No": 4,
                    "Depends on context": 5
                }
            },

            "Q9": {
                "question": "I plan carefully and work hard to reach my goals with attention to detail.",
                "trait": "Responsibility",
                "weight": 2,
                "reverse_scoring": False,
                "options": {
                    "Strongly disagree": 1,
                    "Disagree": 2,
                    "Neither agree/disagree": 3,
                    "Agree": 4,
                    "Strongly agree": 5
                }
            },

            "Q10": {
                "question": "I take my duties seriously and make sure to finish tasks properly and on time.",
                "trait": "Responsibility",
                "weight": 2,
                "reverse_scoring": False,
                "options": {
                    "Strongly disagree": 1,
                    "Disagree": 2,
                    "Neither agree/disagree": 3,
                    "Agree": 4,
                    "Strongly agree": 5
                }
            },

            "Q11": {
                "question": "I have never lied to anyone in my life.",
                "trait": "Dishonesty",
                "weight": 2,
                "reverse_scoring": True,
                "red_flag": True,
                "options": {
                    "Strongly disagree": 5,
                    "Disagree": 4,
                    "Neither agree/disagree": 3,
                    "Agree": 2,
                    "Strongly agree": 1
                }
            }
        }
    }
}