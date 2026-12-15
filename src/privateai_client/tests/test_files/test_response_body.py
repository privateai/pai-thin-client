age_repsonse_1 = [
    {
        "entities": [
            {
                "text": "32",
                "location": {"stt_idx": 2, "end_idx": 4},
                "best_label": "AGE",
                "labels": {"AGE": 0.9599081873893738},
                "analysis_result": {
                    "formatted": 32,
                    "subtypes": [],
                    "validation_assertions": [],
                },
            }
        ],
        "entities_present": True,
        "characters_processed": 30,
        "languages_detected": {"en": 0.9850051403045654},
    }
]


age_repsonse_2 = [
    {
        "entities": [
            {
                "text": "32",
                "location": {"stt_idx": 2, "end_idx": 4},
                "best_label": "AGE",
                "labels": {"AGE": 0.9599081873893738},
                "analysis_result": {
                    "formatted": None,
                    "subtypes": [],
                    "validation_assertions": [],
                },
            }
        ],
        "entities_present": True,
        "characters_processed": 30,
        "languages_detected": {"en": 0.9850051403045654},
    }
]


date_response_1 = [
    {
        "entities": [
            {
                "text": "1990-01-01",
                "location": {"stt_idx": 9, "end_idx": 19},
                "best_label": "DOB",
                "labels": {"DOB": 0.8460723161697388, "DATE": 0.07507945299148559},
                "analysis_result": {
                    "formatted": "1990-01-01T00:00:00",
                    "subtypes": [
                        {"formatted": "1", "label": "DAY"},
                        {"formatted": "1", "label": "MONTH"},
                        {"formatted": "1990", "label": "YEAR"},
                    ],
                    "validation_assertions": [],
                },
            }
        ],
        "entities_present": True,
        "characters_processed": 20,
        "languages_detected": {"en": 0.7509669661521912},
    }
]


date_response_2 = [
    {
        "entities": [
            {
                "text": "1990-01-01",
                "location": {"stt_idx": 9, "end_idx": 19},
                "best_label": "DOB",
                "labels": {"DOB": 0.8460723161697388, "DATE": 0.07507945299148559},
                "analysis_result": {
                    "formatted": "1990-01-01T00:00:00",
                    "subtypes": [
                        {
                            "formatted": "1",
                            "label": "DAY",
                            "location": {"stt_idx": 17, "end_idx": 19},
                        },
                        {
                            "formatted": "1",
                            "label": "MONTH",
                            "location": {"stt_idx": 14, "end_idx": 16},
                        },
                        {
                            "formatted": "1990",
                            "label": "YEAR",
                            "location": {"stt_idx": 9, "end_idx": 13},
                        },
                    ],
                    "validation_assertions": [],
                },
            }
        ],
        "entities_present": True,
        "characters_processed": 20,
        "languages_detected": {"en": 0.7509669661521912},
    }
]


process_text_1 = [
    "Case info. Good afternoon. Thank you for calling the Georgia Division of Transportation. My name is miss Johanna, and it is a pleasure assisting you today. For security reasons, may I please have either your Social Security number or your case number? 614-5555 01. Thank you so much. Could you please verify your name, your date of birth, and the name of the other parent on the case you are calling for? Jiminy Cricket. 12345. I am Bob Douglas. Thank you, ma am. And lastly, could you please verify your address, phone number, and email? 123 Fake St, Atlanta, Georgia 40234, You said my phone number? Phone number and email, please. 555-666-7777@bob.douglas@gmail.com. Alright, ma am. Thank you so much for verifying that information today."
]

processed_text_response_1 = [
    {
        "entities": [
            {
                "processed_text": "ORGANIZATION_1",
                "text": "info",
                "location": {
                    "stt_idx": 5,
                    "end_idx": 9,
                    "stt_idx_processed": 5,
                    "end_idx_processed": 21,
                },
                "best_label": "ORGANIZATION",
                "labels": {"ORGANIZATION": 0.5608},
            },
            {
                "processed_text": "ORGANIZATION_2",
                "text": "Georgia Division of Transportation",
                "location": {
                    "stt_idx": 53,
                    "end_idx": 87,
                    "stt_idx_processed": 65,
                    "end_idx_processed": 81,
                },
                "best_label": "ORGANIZATION",
                "labels": {
                    "LOCATION": 0.1905,
                    "ORGANIZATION": 0.9191,
                    "LOCATION_STATE": 0.1953,
                },
            },
            {
                "processed_text": "NAME_GIVEN_1",
                "text": "Johanna",
                "location": {
                    "stt_idx": 105,
                    "end_idx": 112,
                    "stt_idx_processed": 99,
                    "end_idx_processed": 113,
                },
                "best_label": "NAME_GIVEN",
                "labels": {"NAME": 0.9123, "NAME_GIVEN": 0.917},
            },
            {
                "processed_text": "NUMERICAL_PII_1",
                "text": "614-5555 01",
                "location": {
                    "stt_idx": 252,
                    "end_idx": 263,
                    "stt_idx_processed": 253,
                    "end_idx_processed": 270,
                },
                "best_label": "NUMERICAL_PII",
                "labels": {"NUMERICAL_PII": 0.9335},
            },
            {
                "processed_text": "NAME_1",
                "text": "Jiminy Cricket",
                "location": {
                    "stt_idx": 405,
                    "end_idx": 419,
                    "stt_idx_processed": 412,
                    "end_idx_processed": 420,
                },
                "best_label": "NAME",
                "labels": {"NAME": 0.9329, "NAME_GIVEN": 0.3458, "NAME_FAMILY": 0.296},
            },
            {
                "processed_text": "DOB_1",
                "text": "12345",
                "location": {
                    "stt_idx": 421,
                    "end_idx": 426,
                    "stt_idx_processed": 422,
                    "end_idx_processed": 429,
                },
                "best_label": "DOB",
                "labels": {"DOB": 0.9707},
            },
            {
                "processed_text": "NAME_2",
                "text": "Bob Douglas",
                "location": {
                    "stt_idx": 433,
                    "end_idx": 444,
                    "stt_idx_processed": 436,
                    "end_idx_processed": 444,
                },
                "best_label": "NAME",
                "labels": {"NAME_FAMILY": 0.5939, "NAME_GIVEN": 0.2492, "NAME": 0.9162},
            },
            {
                "processed_text": "LOCATION_ADDRESS_1",
                "text": "123 Fake St, Atlanta, Georgia 40234",
                "location": {
                    "stt_idx": 539,
                    "end_idx": 574,
                    "stt_idx_processed": 539,
                    "end_idx_processed": 559,
                },
                "best_label": "LOCATION_ADDRESS",
                "labels": {
                    "LOCATION": 0.9145,
                    "LOCATION_ZIP": 0.1365,
                    "LOCATION_ADDRESS": 0.934,
                    "LOCATION_CITY": 0.189,
                    "LOCATION_STATE": 0.1846,
                    "LOCATION_ADDRESS_STREET": 0.2914,
                },
            },
            {
                "processed_text": "PHONE_NUMBER_1",
                "text": "555-666-7777",
                "location": {
                    "stt_idx": 634,
                    "end_idx": 646,
                    "stt_idx_processed": 619,
                    "end_idx_processed": 635,
                },
                "best_label": "PHONE_NUMBER",
                "labels": {"PHONE_NUMBER": 0.8716},
            },
            {
                "processed_text": "EMAIL_ADDRESS_1",
                "text": "bob.douglas@gmail.com",
                "location": {
                    "stt_idx": 647,
                    "end_idx": 668,
                    "stt_idx_processed": 636,
                    "end_idx_processed": 653,
                },
                "best_label": "EMAIL_ADDRESS",
                "labels": {"EMAIL_ADDRESS": 0.8037},
            },
        ],
        "entities_present": True,
        "characters_processed": 741,
        "languages_detected": {"en": 0.8577668070793152},
        "processed_text": "Case [ORGANIZATION_1]. Good afternoon. Thank you for calling the [ORGANIZATION_2]. My name is miss [NAME_GIVEN_1], and it is a pleasure assisting you today. For security reasons, may I please have either your Social Security number or your case number? [NUMERICAL_PII_1]. Thank you so much. Could you please verify your name, your date of birth, and the name of the other parent on the case you are calling for? [NAME_1]. [DOB_1]. I am [NAME_2]. Thank you, ma am. And lastly, could you please verify your address, phone number, and email? [LOCATION_ADDRESS_1], You said my phone number? Phone number and email, please. [PHONE_NUMBER_1]@[EMAIL_ADDRESS_1]. Alright, ma am. Thank you so much for verifying that information today.",
    }
]


processed_text_response_2 = [
    {
        "entities": [
            {
                "processed_text": "####",
                "text": "info",
                "location": {
                    "stt_idx": 5,
                    "end_idx": 9,
                    "stt_idx_processed": 5,
                    "end_idx_processed": 9,
                },
                "best_label": "ORGANIZATION",
                "labels": {"ORGANIZATION": 0.5608},
            },
            {
                "processed_text": "##################################",
                "text": "Georgia Division of Transportation",
                "location": {
                    "stt_idx": 53,
                    "end_idx": 87,
                    "stt_idx_processed": 53,
                    "end_idx_processed": 87,
                },
                "best_label": "ORGANIZATION",
                "labels": {
                    "LOCATION": 0.1905,
                    "ORGANIZATION": 0.9191,
                    "LOCATION_STATE": 0.1953,
                },
            },
            {
                "processed_text": "#######",
                "text": "Johanna",
                "location": {
                    "stt_idx": 105,
                    "end_idx": 112,
                    "stt_idx_processed": 105,
                    "end_idx_processed": 112,
                },
                "best_label": "NAME_GIVEN",
                "labels": {"NAME": 0.9123, "NAME_GIVEN": 0.917},
            },
            {
                "processed_text": "###########",
                "text": "614-5555 01",
                "location": {
                    "stt_idx": 252,
                    "end_idx": 263,
                    "stt_idx_processed": 252,
                    "end_idx_processed": 263,
                },
                "best_label": "NUMERICAL_PII",
                "labels": {"NUMERICAL_PII": 0.9335},
            },
            {
                "processed_text": "##############",
                "text": "Jiminy Cricket",
                "location": {
                    "stt_idx": 405,
                    "end_idx": 419,
                    "stt_idx_processed": 405,
                    "end_idx_processed": 419,
                },
                "best_label": "NAME",
                "labels": {"NAME": 0.9329, "NAME_GIVEN": 0.3458, "NAME_FAMILY": 0.296},
            },
            {
                "processed_text": "#####",
                "text": "12345",
                "location": {
                    "stt_idx": 421,
                    "end_idx": 426,
                    "stt_idx_processed": 421,
                    "end_idx_processed": 426,
                },
                "best_label": "DOB",
                "labels": {"DOB": 0.9707},
            },
            {
                "processed_text": "###########",
                "text": "Bob Douglas",
                "location": {
                    "stt_idx": 433,
                    "end_idx": 444,
                    "stt_idx_processed": 433,
                    "end_idx_processed": 444,
                },
                "best_label": "NAME",
                "labels": {"NAME_FAMILY": 0.5939, "NAME_GIVEN": 0.2492, "NAME": 0.9162},
            },
            {
                "processed_text": "###################################",
                "text": "123 Fake St, Atlanta, Georgia 40234",
                "location": {
                    "stt_idx": 539,
                    "end_idx": 574,
                    "stt_idx_processed": 539,
                    "end_idx_processed": 574,
                },
                "best_label": "LOCATION_ADDRESS",
                "labels": {
                    "LOCATION": 0.9145,
                    "LOCATION_ZIP": 0.1365,
                    "LOCATION_ADDRESS": 0.934,
                    "LOCATION_CITY": 0.189,
                    "LOCATION_STATE": 0.1846,
                    "LOCATION_ADDRESS_STREET": 0.2914,
                },
            },
            {
                "processed_text": "############",
                "text": "555-666-7777",
                "location": {
                    "stt_idx": 634,
                    "end_idx": 646,
                    "stt_idx_processed": 634,
                    "end_idx_processed": 646,
                },
                "best_label": "PHONE_NUMBER",
                "labels": {"PHONE_NUMBER": 0.8716},
            },
            {
                "processed_text": "#####################",
                "text": "bob.douglas@gmail.com",
                "location": {
                    "stt_idx": 647,
                    "end_idx": 668,
                    "stt_idx_processed": 647,
                    "end_idx_processed": 668,
                },
                "best_label": "EMAIL_ADDRESS",
                "labels": {"EMAIL_ADDRESS": 0.8037},
            },
        ],
        "entities_present": True,
        "characters_processed": 741,
        "languages_detected": {"en": 0.8577668070793152},
        "processed_text": "Case ####. Good afternoon. Thank you for calling the ##################################. My name is miss #######, and it is a pleasure assisting you today. For security reasons, may I please have either your Social Security number or your case number? ###########. Thank you so much. Could you please verify your name, your date of birth, and the name of the other parent on the case you are calling for? ##############. #####. I am ###########. Thank you, ma am. And lastly, could you please verify your address, phone number, and email? ###################################, You said my phone number? Phone number and email, please. ############@#####################. Alright, ma am. Thank you so much for verifying that information today.",
    }
]


process_text_3 = [
    "Operator: Thanks for calling City Help Line, my name is Sean James. May I ask who I'm speaking with today?",
    "Caller: Ummmm... yes my name is Russel Forkton. How are you?",
    "Operator: I'm good, thanks for asking. Is it ok if I call you Russel?",
    "Caller: Yes that is ok.",
    "Operator: Russel... can you tell me, how can I help you today?",
    "Caller: I woke up this morning with some pain in my left side, a sore throat, and a nasty cough. I'm curious if I need to visit a doctor, or if I can just go to a pharmacy and get some OTC drugs.",
    "Operator: Can I ask you a few more questions? Can you let me know your which city are you located in and your postal code? What's your health card number? And how long have you been feeling unwell? ",
    "Caller: I'm currently in Anchorage, Alaska. Whats a postal code? ... do you mean a zip code? If so, mine is 99515. My medicaid number is 12387654. I've only felt all these symptoms this morning, when I woke up. But I was vomitting 3 days ago on Monday.",
    "Operator: Thanks for sharing that info. Apologies, yes I meant zip code. I just moved here from France........ To complete your profile, can you tell me what is your date of borth and the expiry on your medicaid card?",
    "Caller: My date of birth is February 28, 1988. And my medicaid card expires on June 6th 2024",
    "Operator: What were you doing on Monday before you vomitted?",
    "Caller: I was out at Darcy's Restaurant on Linx Drive. It was opening week and the food was good. I had the char but the first order tasted odd. So I sent back and got the beef tacos. Other than that, I didn't do much that day or the days prior.",
    "Operator: Sounds like you may have food poissoning. Have you experienced that before?",
    "Caller: Yes, I had food poissioning about 3 months ago.",
    "Operator: Do you have an exact date?",
    "Caller: Umm.. that was a whiile ago... maybe about February 10, 2023? But I can't be sure.",
    "Operator: Did they prescibe you SootheDrug?",
    "Caller: Yes, that worked great! Thinking about it... if you can give me that I should be ggood.",
    "Operator: I can prescribe some medicine for you at the local pharmacy. If you give me your credit card number, I can put it on file and you can pick it up at the Samo Pharmacy on Arctic Blvd.",
    "Caller: Yes that sounds great! My card is 7283-1234-5678-1290 expiring 10/23 and CCV 009.",
    "Operator: And to make sure I'm prescibing the right medication, can you let me know your age and any relevent medical history?",
    "Caller: I'm 35 and have no major medical concerns. I just have a small allergy to dogs.",
    "Operator: Sounds good. I've sent a prescription to your local pharamcy. You should be able to pick it up by 4pm today.",
]

processed_text_response_3 = [
    {
        "entities": [
            {
                "processed_text": "OCCUPATION_1",
                "text": "Operator",
                "location": {
                    "stt_idx": 0,
                    "end_idx": 8,
                    "stt_idx_processed": 0,
                    "end_idx_processed": 14,
                },
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9154},
            },
            {
                "processed_text": "ORGANIZATION_1",
                "text": "City Help Line",
                "location": {
                    "stt_idx": 29,
                    "end_idx": 43,
                    "stt_idx_processed": 35,
                    "end_idx_processed": 51,
                },
                "best_label": "ORGANIZATION",
                "labels": {"ORGANIZATION": 0.8928},
            },
            {
                "processed_text": "NAME_1",
                "text": "Sean James",
                "location": {
                    "stt_idx": 56,
                    "end_idx": 66,
                    "stt_idx_processed": 64,
                    "end_idx_processed": 72,
                },
                "best_label": "NAME",
                "labels": {"NAME_FAMILY": 0.4619, "NAME_GIVEN": 0.3694, "NAME": 0.9123},
            },
        ],
        "entities_present": True,
        "characters_processed": 106,
        "languages_detected": {"en": 0.9740498065948486},
        "processed_text": "[OCCUPATION_1]: Thanks for calling [ORGANIZATION_1], my name is [NAME_1]. May I ask who I'm speaking with today?",
    },
    {
        "entities": [
            {
                "processed_text": "NAME_2",
                "text": "Russel Forkton",
                "location": {
                    "stt_idx": 32,
                    "end_idx": 46,
                    "stt_idx_processed": 32,
                    "end_idx_processed": 40,
                },
                "best_label": "NAME",
                "labels": {"NAME_FAMILY": 0.4572, "NAME": 0.9099, "NAME_GIVEN": 0.3878},
            }
        ],
        "entities_present": True,
        "characters_processed": 60,
        "languages_detected": {"en": 0.8560548424720764},
        "processed_text": "Caller: Ummmm... yes my name is [NAME_2]. How are you?",
    },
    {
        "entities": [
            {
                "processed_text": "OCCUPATION_1",
                "text": "Operator",
                "location": {
                    "stt_idx": 0,
                    "end_idx": 8,
                    "stt_idx_processed": 0,
                    "end_idx_processed": 14,
                },
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9078},
            },
            {
                "processed_text": "NAME_GIVEN_1",
                "text": "Russel",
                "location": {
                    "stt_idx": 62,
                    "end_idx": 68,
                    "stt_idx_processed": 68,
                    "end_idx_processed": 82,
                },
                "best_label": "NAME_GIVEN",
                "labels": {"NAME_GIVEN": 0.9044, "NAME": 0.9056},
            },
        ],
        "entities_present": True,
        "characters_processed": 69,
        "languages_detected": {"en": 0.9290556311607361},
        "processed_text": "[OCCUPATION_1]: I'm good, thanks for asking. Is it ok if I call you [NAME_GIVEN_1]?",
    },
    {
        "entities": [],
        "entities_present": False,
        "characters_processed": 23,
        "languages_detected": {"en": 0.8519818782806396},
        "processed_text": "Caller: Yes that is ok.",
    },
    {
        "entities": [
            {
                "processed_text": "OCCUPATION_1",
                "text": "Operator",
                "location": {
                    "stt_idx": 0,
                    "end_idx": 8,
                    "stt_idx_processed": 0,
                    "end_idx_processed": 14,
                },
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9077},
            },
            {
                "processed_text": "NAME_GIVEN_1",
                "text": "Russel",
                "location": {
                    "stt_idx": 10,
                    "end_idx": 16,
                    "stt_idx_processed": 16,
                    "end_idx_processed": 30,
                },
                "best_label": "NAME_GIVEN",
                "labels": {"NAME": 0.9082, "NAME_GIVEN": 0.8962},
            },
        ],
        "entities_present": True,
        "characters_processed": 62,
        "languages_detected": {"en": 0.955325722694397},
        "processed_text": "[OCCUPATION_1]: [NAME_GIVEN_1]... can you tell me, how can I help you today?",
    },
    {
        "entities": [
            {
                "processed_text": "OCCUPATION_2",
                "text": "doctor",
                "location": {
                    "stt_idx": 130,
                    "end_idx": 136,
                    "stt_idx_processed": 130,
                    "end_idx_processed": 144,
                },
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9291},
            }
        ],
        "entities_present": True,
        "characters_processed": 195,
        "languages_detected": {"en": 0.9391918182373047},
        "processed_text": "Caller: I woke up this morning with some pain in my left side, a sore throat, and a nasty cough. I'm curious if I need to visit a [OCCUPATION_2], or if I can just go to a pharmacy and get some OTC drugs.",
    },
    {
        "entities": [
            {
                "processed_text": "OCCUPATION_1",
                "text": "Operator",
                "location": {
                    "stt_idx": 0,
                    "end_idx": 8,
                    "stt_idx_processed": 0,
                    "end_idx_processed": 14,
                },
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9184},
            }
        ],
        "entities_present": True,
        "characters_processed": 198,
        "languages_detected": {"en": 0.9883536100387573},
        "processed_text": "[OCCUPATION_1]: Can I ask you a few more questions? Can you let me know your which city are you located in and your postal code? What's your health card number? And how long have you been feeling unwell? ",
    },
    {
        "entities": [
            {
                "processed_text": "LOCATION_1",
                "text": "Anchorage, Alaska",
                "location": {
                    "stt_idx": 25,
                    "end_idx": 42,
                    "stt_idx_processed": 25,
                    "end_idx_processed": 37,
                },
                "best_label": "LOCATION",
                "labels": {
                    "LOCATION_STATE": 0.3351,
                    "LOCATION": 0.9298,
                    "LOCATION_CITY": 0.5054,
                },
            },
            {
                "processed_text": "LOCATION_ZIP_1",
                "text": "99515",
                "location": {
                    "stt_idx": 108,
                    "end_idx": 113,
                    "stt_idx_processed": 103,
                    "end_idx_processed": 119,
                },
                "best_label": "LOCATION_ZIP",
                "labels": {"LOCATION": 0.9439, "LOCATION_ZIP": 0.9571},
            },
            {
                "processed_text": "HEALTHCARE_NUMBER_1",
                "text": "12387654",
                "location": {
                    "stt_idx": 137,
                    "end_idx": 145,
                    "stt_idx_processed": 143,
                    "end_idx_processed": 164,
                },
                "best_label": "HEALTHCARE_NUMBER",
                "labels": {"HEALTHCARE_NUMBER": 0.9319},
            },
            {
                "processed_text": "DURATION_1",
                "text": "3 days",
                "location": {
                    "stt_idx": 231,
                    "end_idx": 237,
                    "stt_idx_processed": 250,
                    "end_idx_processed": 262,
                },
                "best_label": "DURATION",
                "labels": {"DURATION": 0.9353},
            },
        ],
        "entities_present": True,
        "characters_processed": 252,
        "languages_detected": {"en": 0.9291459321975708},
        "processed_text": "Caller: I'm currently in [LOCATION_1]. Whats a postal code? ... do you mean a zip code? If so, mine is [LOCATION_ZIP_1]. My medicaid number is [HEALTHCARE_NUMBER_1]. I've only felt all these symptoms this morning, when I woke up. But I was vomitting [DURATION_1] ago on Monday.",
    },
    {
        "entities": [
            {
                "processed_text": "OCCUPATION_1",
                "text": "Operator",
                "location": {
                    "stt_idx": 0,
                    "end_idx": 8,
                    "stt_idx_processed": 0,
                    "end_idx_processed": 14,
                },
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9264},
            },
            {
                "processed_text": "LOCATION_COUNTRY_1",
                "text": "France",
                "location": {
                    "stt_idx": 96,
                    "end_idx": 102,
                    "stt_idx_processed": 102,
                    "end_idx_processed": 122,
                },
                "best_label": "LOCATION_COUNTRY",
                "labels": {"LOCATION": 0.9097, "LOCATION_COUNTRY": 0.935},
            },
        ],
        "entities_present": True,
        "characters_processed": 217,
        "languages_detected": {"en": 0.9049315452575684},
        "processed_text": "[OCCUPATION_1]: Thanks for sharing that info. Apologies, yes I meant zip code. I just moved here from [LOCATION_COUNTRY_1]........ To complete your profile, can you tell me what is your date of borth and the expiry on your medicaid card?",
    },
    {
        "entities": [
            {
                "processed_text": "DOB_1",
                "text": "February 28, 1988",
                "location": {
                    "stt_idx": 28,
                    "end_idx": 45,
                    "stt_idx_processed": 28,
                    "end_idx_processed": 35,
                },
                "best_label": "DOB",
                "labels": {"DOB": 0.94},
            },
            {
                "processed_text": "DATE_1",
                "text": "June 6th 2024",
                "location": {
                    "stt_idx": 79,
                    "end_idx": 92,
                    "stt_idx_processed": 69,
                    "end_idx_processed": 77,
                },
                "best_label": "DATE",
                "labels": {"DATE": 0.8182},
            },
        ],
        "entities_present": True,
        "characters_processed": 92,
        "languages_detected": {"en": 0.9528557062149048},
        "processed_text": "Caller: My date of birth is [DOB_1]. And my medicaid card expires on [DATE_1]",
    },
    {
        "entities": [
            {
                "processed_text": "OCCUPATION_1",
                "text": "Operator",
                "location": {
                    "stt_idx": 0,
                    "end_idx": 8,
                    "stt_idx_processed": 0,
                    "end_idx_processed": 14,
                },
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9133},
            }
        ],
        "entities_present": True,
        "characters_processed": 60,
        "languages_detected": {"en": 0.9941988587379456},
        "processed_text": "[OCCUPATION_1]: What were you doing on Monday before you vomitted?",
    },
    {
        "entities": [
            {
                "processed_text": "ORGANIZATION_2",
                "text": "Darcy's Restaurant",
                "location": {
                    "stt_idx": 21,
                    "end_idx": 39,
                    "stt_idx_processed": 21,
                    "end_idx_processed": 37,
                },
                "best_label": "ORGANIZATION",
                "labels": {"ORGANIZATION": 0.9021},
            },
            {
                "processed_text": "LOCATION_ADDRESS_STREET_1",
                "text": "Linx Drive",
                "location": {
                    "stt_idx": 43,
                    "end_idx": 53,
                    "stt_idx_processed": 41,
                    "end_idx_processed": 68,
                },
                "best_label": "LOCATION_ADDRESS_STREET",
                "labels": {
                    "LOCATION_ADDRESS": 0.8488,
                    "LOCATION": 0.9141,
                    "LOCATION_ADDRESS_STREET": 0.9164,
                },
            },
            {
                "processed_text": "DURATION_2",
                "text": "day",
                "location": {
                    "stt_idx": 223,
                    "end_idx": 226,
                    "stt_idx_processed": 238,
                    "end_idx_processed": 250,
                },
                "best_label": "DURATION",
                "labels": {"DURATION": 0.6547},
            },
            {
                "processed_text": "DURATION_2",
                "text": "days",
                "location": {
                    "stt_idx": 234,
                    "end_idx": 238,
                    "stt_idx_processed": 258,
                    "end_idx_processed": 270,
                },
                "best_label": "DURATION",
                "labels": {"DURATION": 0.6487},
            },
        ],
        "entities_present": True,
        "characters_processed": 245,
        "languages_detected": {"en": 0.9937317967414856},
        "processed_text": "Caller: I was out at [ORGANIZATION_2] on [LOCATION_ADDRESS_STREET_1]. It was opening week and the food was good. I had the char but the first order tasted odd. So I sent back and got the beef tacos. Other than that, I didn't do much that [DURATION_2] or the [DURATION_2] prior.",
    },
    {
        "entities": [
            {
                "processed_text": "OCCUPATION_1",
                "text": "Operator",
                "location": {
                    "stt_idx": 0,
                    "end_idx": 8,
                    "stt_idx_processed": 0,
                    "end_idx_processed": 14,
                },
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9245},
            }
        ],
        "entities_present": True,
        "characters_processed": 85,
        "languages_detected": {"en": 0.9612001776695251},
        "processed_text": "[OCCUPATION_1]: Sounds like you may have food poissoning. Have you experienced that before?",
    },
    {
        "entities": [
            {
                "processed_text": "CONDITION_1",
                "text": "food poissioning",
                "location": {
                    "stt_idx": 19,
                    "end_idx": 35,
                    "stt_idx_processed": 19,
                    "end_idx_processed": 32,
                },
                "best_label": "CONDITION",
                "labels": {"CONDITION": 0.6801},
            },
            {
                "processed_text": "DURATION_3",
                "text": "3 months",
                "location": {
                    "stt_idx": 42,
                    "end_idx": 50,
                    "stt_idx_processed": 39,
                    "end_idx_processed": 51,
                },
                "best_label": "DURATION",
                "labels": {"DURATION": 0.9432},
            },
        ],
        "entities_present": True,
        "characters_processed": 95,
        "languages_detected": {"en": 0.9663041830062866},
        "processed_text": "Caller: Yes, I had [CONDITION_1] about [DURATION_3] ago. But the sore throat, and cough are new.",
    },
    {
        "entities": [
            {
                "processed_text": "OCCUPATION_1",
                "text": "Operator",
                "location": {
                    "stt_idx": 0,
                    "end_idx": 8,
                    "stt_idx_processed": 0,
                    "end_idx_processed": 14,
                },
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9136},
            },
            {
                "processed_text": "CONDITION_2",
                "text": "food poisoning",
                "location": {
                    "stt_idx": 66,
                    "end_idx": 80,
                    "stt_idx_processed": 72,
                    "end_idx_processed": 85,
                },
                "best_label": "CONDITION",
                "labels": {"CONDITION": 0.6422},
            },
        ],
        "entities_present": True,
        "characters_processed": 81,
        "languages_detected": {"en": 0.9489797949790955},
        "processed_text": "[OCCUPATION_1]: Do you have an exact date for your last experience with [CONDITION_2]?",
    },
    {
        "entities": [
            {
                "processed_text": "DATE_2",
                "text": "February 10, 2023",
                "location": {
                    "stt_idx": 50,
                    "end_idx": 67,
                    "stt_idx_processed": 50,
                    "end_idx_processed": 58,
                },
                "best_label": "DATE",
                "labels": {"DATE": 0.9292},
            }
        ],
        "entities_present": True,
        "characters_processed": 89,
        "languages_detected": {"en": 0.9939161539077759},
        "processed_text": "Caller: Umm.. that was a while ago... maybe about [DATE_2]? But I can't be sure.",
    },
    {
        "entities": [
            {
                "processed_text": "OCCUPATION_1",
                "text": "Operator",
                "location": {
                    "stt_idx": 0,
                    "end_idx": 8,
                    "stt_idx_processed": 0,
                    "end_idx_processed": 14,
                },
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9193},
            },
            {
                "processed_text": "DRUG_1",
                "text": "SootheDrug",
                "location": {
                    "stt_idx": 32,
                    "end_idx": 42,
                    "stt_idx_processed": 38,
                    "end_idx_processed": 46,
                },
                "best_label": "DRUG",
                "labels": {"DRUG": 0.8853},
            },
        ],
        "entities_present": True,
        "characters_processed": 43,
        "languages_detected": {"en": 0.9090543389320374},
        "processed_text": "[OCCUPATION_1]: Did they prescibe you [DRUG_1]?",
    },
    {
        "entities": [],
        "entities_present": False,
        "characters_processed": 95,
        "languages_detected": {"en": 0.9646866321563721},
        "processed_text": "Caller: Yes, that worked great! Thinking about it... if you can give me that I should be ggood.",
    },
    {
        "entities": [
            {
                "processed_text": "OCCUPATION_1",
                "text": "Operator",
                "location": {
                    "stt_idx": 0,
                    "end_idx": 8,
                    "stt_idx_processed": 0,
                    "end_idx_processed": 14,
                },
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9161},
            },
            {
                "processed_text": "ORGANIZATION_MEDICAL_FACILITY_1",
                "text": "Samo Pharmacy",
                "location": {
                    "stt_idx": 162,
                    "end_idx": 175,
                    "stt_idx_processed": 168,
                    "end_idx_processed": 201,
                },
                "best_label": "ORGANIZATION_MEDICAL_FACILITY",
                "labels": {
                    "ORGANIZATION": 0.9193,
                    "ORGANIZATION_MEDICAL_FACILITY": 0.9447,
                },
            },
            {
                "processed_text": "LOCATION_ADDRESS_STREET_2",
                "text": "Arctic Blvd",
                "location": {
                    "stt_idx": 179,
                    "end_idx": 190,
                    "stt_idx_processed": 205,
                    "end_idx_processed": 232,
                },
                "best_label": "LOCATION_ADDRESS_STREET",
                "labels": {
                    "LOCATION_ADDRESS_STREET": 0.8265,
                    "LOCATION": 0.8753,
                    "LOCATION_ADDRESS": 0.7098,
                },
            },
        ],
        "entities_present": True,
        "characters_processed": 191,
        "languages_detected": {"en": 0.9311161041259766},
        "processed_text": "[OCCUPATION_1]: I can prescribe some medicine for you at the local pharmacy. If you give me your credit card number, I can put it on file and you can pick it up at the [ORGANIZATION_MEDICAL_FACILITY_1] on [LOCATION_ADDRESS_STREET_2].",
    },
    {
        "entities": [
            {
                "processed_text": "CREDIT_CARD_1",
                "text": "7283-1234-5678-1290",
                "location": {
                    "stt_idx": 42,
                    "end_idx": 61,
                    "stt_idx_processed": 42,
                    "end_idx_processed": 57,
                },
                "best_label": "CREDIT_CARD",
                "labels": {"CREDIT_CARD": 0.9109},
            },
            {
                "processed_text": "CREDIT_CARD_EXPIRATION_1",
                "text": "10/23",
                "location": {
                    "stt_idx": 71,
                    "end_idx": 76,
                    "stt_idx_processed": 67,
                    "end_idx_processed": 93,
                },
                "best_label": "CREDIT_CARD_EXPIRATION",
                "labels": {"CREDIT_CARD_EXPIRATION": 0.9216},
            },
            {
                "processed_text": "CVV_1",
                "text": "009",
                "location": {
                    "stt_idx": 85,
                    "end_idx": 88,
                    "stt_idx_processed": 102,
                    "end_idx_processed": 109,
                },
                "best_label": "CVV",
                "labels": {"CVV": 0.9527},
            },
        ],
        "entities_present": True,
        "characters_processed": 89,
        "languages_detected": {"en": 0.6855595111846924},
        "processed_text": "Caller: Yes that sounds great! My card is [CREDIT_CARD_1] expiring [CREDIT_CARD_EXPIRATION_1] and CCV [CVV_1].",
    },
    {
        "entities": [
            {
                "processed_text": "OCCUPATION_1",
                "text": "Operator",
                "location": {
                    "stt_idx": 0,
                    "end_idx": 8,
                    "stt_idx_processed": 0,
                    "end_idx_processed": 14,
                },
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.917},
            }
        ],
        "entities_present": True,
        "characters_processed": 126,
        "languages_detected": {"en": 0.9271936416625977},
        "processed_text": "[OCCUPATION_1]: And to make sure I'm prescibing the right medication, can you let me know your age and any relevent medical history?",
    },
    {
        "entities": [
            {
                "processed_text": "AGE_1",
                "text": "35",
                "location": {
                    "stt_idx": 12,
                    "end_idx": 14,
                    "stt_idx_processed": 12,
                    "end_idx_processed": 19,
                },
                "best_label": "AGE",
                "labels": {"AGE": 0.9528},
            },
            {
                "processed_text": "CONDITION_3",
                "text": "small allergy to dogs",
                "location": {
                    "stt_idx": 65,
                    "end_idx": 86,
                    "stt_idx_processed": 70,
                    "end_idx_processed": 83,
                },
                "best_label": "CONDITION",
                "labels": {"CONDITION": 0.7742},
            },
        ],
        "entities_present": True,
        "characters_processed": 87,
        "languages_detected": {"en": 0.9749331474304199},
        "processed_text": "Caller: I'm [AGE_1] and have no major medical concerns. I just have a [CONDITION_3].",
    },
    {
        "entities": [
            {
                "processed_text": "OCCUPATION_1",
                "text": "Operator",
                "location": {
                    "stt_idx": 0,
                    "end_idx": 8,
                    "stt_idx_processed": 0,
                    "end_idx_processed": 14,
                },
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9297},
            },
            {
                "processed_text": "OCCUPATION_3",
                "text": "pharam",
                "location": {
                    "stt_idx": 62,
                    "end_idx": 68,
                    "stt_idx_processed": 68,
                    "end_idx_processed": 82,
                },
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.544},
            },
            {
                "processed_text": "TIME_1",
                "text": "4pm",
                "location": {
                    "stt_idx": 108,
                    "end_idx": 111,
                    "stt_idx_processed": 122,
                    "end_idx_processed": 130,
                },
                "best_label": "TIME",
                "labels": {"TIME": 0.9437},
            },
        ],
        "entities_present": True,
        "characters_processed": 118,
        "languages_detected": {"en": 0.9650671482086182},
        "processed_text": "[OCCUPATION_1]: Sounds good. I've sent a prescription to your local [OCCUPATION_3]cy. You should be able to pick it up by [TIME_1] today.",
    },
]


analyze_text_1 = [
    "Operator: Thanks for calling City Help Line, my name is Sean James. May I ask who I'm speaking with today? \nCaller: Ummmm... yes my name is Russel Forkton. How are you? \nOperator: I'm good, thanks for asking. Is it ok if I call you Russel? \nCaller: Yes that is ok. \nOperator: Russel... can you tell me, how can I help you today? \nCaller: I work up this morning with some pain in my left side, a sore throat, and a nasty cough. I'm curious if I need to visit a doctor, or if I can just go to a pharmacy and get some OTC drugs.\nOperator: Can I ask you a few more questions? Can you let me know your which city are you located in and your postal code? What's your health card number? And how long have you been feeling un well? \nCaller: I'm currently in Anchorage, Alaska. Whats a postal code? ... do you mean a zip code? If so, mine is 99515. My medicaid number is 12387654. I've only felt all these symptoms this morning, when I woke up. But I was vomitting 3 days ago on Monday. \nOperator: Thanks for sharing that info. Apologies, yes I meant zip code. I just moved here from France........What were you doing on Monday before you vomitted? \nCaller: I was out at Darcy's Restaurant on Linx Drive. It was opening week and the food was good. I had the char but the first order tasted odd. So I sent back and got the beef tacos. Other than that, I didn't do much that day or the days prior. \nOperator: Sounds like you may have food poissoning. I can prescribe some medicine for you at the local pharmacy. If you give me your credit card number, I can put it on file and you can pick it up at the Samo Pharmacy on Arctic Blvd. \nCaller: Yes that sounds great! My card is 7283-1234-5678-1290 expiring 10/23 and CCV 009. \nOperator: And to make sure I'm prescibing the right medication, can you let me know your age and any relevent medical history? \nCaller: I'm 35 and have no major medical concerns. I just have a small allergy to dogs. \nOperator: Sounds good. I've sent a prescription to your local pahramcy. You should be ablr to pick it up by 4pm today."
]
analyze_response_1 = [
    {
        "entities": [
            {
                "text": "Operator",
                "location": {"stt_idx": 0, "end_idx": 8},
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9141576886177063},
            },
            {
                "text": "City Help Line",
                "location": {"stt_idx": 29, "end_idx": 43},
                "best_label": "ORGANIZATION",
                "labels": {"ORGANIZATION": 0.899942139784495},
            },
            {
                "text": "Sean James",
                "location": {"stt_idx": 56, "end_idx": 66},
                "best_label": "NAME",
                "labels": {
                    "NAME_GIVEN": 0.36585991382598876,
                    "NAME": 0.911472886800766,
                    "NAME_FAMILY": 0.4618450403213501,
                },
            },
            {
                "text": "Russel Forkton",
                "location": {"stt_idx": 140, "end_idx": 154},
                "best_label": "NAME",
                "labels": {
                    "NAME_GIVEN": 0.3860845480646406,
                    "NAME": 0.9096945077180862,
                    "NAME_FAMILY": 0.4553850442171097,
                },
            },
            {
                "text": "Operator",
                "location": {"stt_idx": 170, "end_idx": 178},
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.911968469619751},
            },
            {
                "text": "Russel",
                "location": {"stt_idx": 232, "end_idx": 238},
                "best_label": "NAME_GIVEN",
                "labels": {"NAME_GIVEN": 0.890722006559372, "NAME": 0.9068656861782074},
            },
            {
                "text": "Operator",
                "location": {"stt_idx": 266, "end_idx": 274},
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9152776002883911},
            },
            {
                "text": "Russel",
                "location": {"stt_idx": 276, "end_idx": 282},
                "best_label": "NAME_GIVEN",
                "labels": {
                    "NAME": 0.9107279181480408,
                    "NAME_GIVEN": 0.8870137333869934,
                },
            },
            {
                "text": "doctor",
                "location": {"stt_idx": 460, "end_idx": 466},
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9222273826599121},
            },
            {
                "text": "Operator",
                "location": {"stt_idx": 526, "end_idx": 534},
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9173893332481384},
            },
            {
                "text": "Anchorage, Alaska",
                "location": {"stt_idx": 751, "end_idx": 768},
                "best_label": "LOCATION",
                "labels": {
                    "LOCATION": 0.9226748943328857,
                    "LOCATION_CITY": 0.5026662595131818,
                    "LOCATION_STATE": 0.33603206802816954,
                },
                "analysis_result": {
                    "subtypes": [
                        {
                            "text": "Anchorage",
                            "label": "LOCATION_CITY",
                            "location": {"stt_idx": 751, "end_idx": 760},
                        },
                        {
                            "text": "Alaska",
                            "label": "LOCATION_STATE",
                            "location": {"stt_idx": 762, "end_idx": 768},
                        },
                    ],
                    "validation_assertions": [],
                },
            },
            {
                "text": "99515",
                "location": {"stt_idx": 834, "end_idx": 839},
                "best_label": "LOCATION_ZIP",
                "labels": {
                    "LOCATION_ZIP": 0.952562689781189,
                    "LOCATION": 0.9334616462389628,
                },
            },
            {
                "text": "12387654",
                "location": {"stt_idx": 863, "end_idx": 871},
                "best_label": "HEALTHCARE_NUMBER",
                "labels": {"HEALTHCARE_NUMBER": 0.9383221715688705},
            },
            {
                "text": "3 days",
                "location": {"stt_idx": 957, "end_idx": 963},
                "best_label": "DURATION",
                "labels": {"DURATION": 0.9456221461296082},
            },
            {
                "text": "Operator",
                "location": {"stt_idx": 980, "end_idx": 988},
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9156421422958374},
            },
            {
                "text": "France",
                "location": {"stt_idx": 1076, "end_idx": 1082},
                "best_label": "LOCATION_COUNTRY",
                "labels": {
                    "LOCATION_COUNTRY": 0.9481866359710693,
                    "LOCATION": 0.934725284576416,
                },
            },
            {
                "text": "Darcy's Restaurant",
                "location": {"stt_idx": 1163, "end_idx": 1181},
                "best_label": "ORGANIZATION",
                "labels": {
                    "NAME": 0.05924723007612758,
                    "NAME_GIVEN": 0.048312795244985156,
                    "ORGANIZATION": 0.9065962582826614,
                },
            },
            {
                "text": "Linx Drive",
                "location": {"stt_idx": 1185, "end_idx": 1195},
                "best_label": "LOCATION_ADDRESS_STREET",
                "labels": {
                    "LOCATION": 0.9210019111633301,
                    "LOCATION_ADDRESS": 0.8472446004549662,
                    "LOCATION_ADDRESS_STREET": 0.9137071371078491,
                },
            },
            {
                "text": "day",
                "location": {"stt_idx": 1365, "end_idx": 1368},
                "best_label": "DURATION",
                "labels": {"DURATION": 0.7074118852615356},
            },
            {
                "text": "days",
                "location": {"stt_idx": 1376, "end_idx": 1380},
                "best_label": "DURATION",
                "labels": {"DURATION": 0.6593054533004761},
            },
            {
                "text": "Operator",
                "location": {"stt_idx": 1389, "end_idx": 1397},
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9270487427711487},
            },
            {
                "text": "Samo Pharmacy",
                "location": {"stt_idx": 1593, "end_idx": 1606},
                "best_label": "ORGANIZATION_MEDICAL_FACILITY",
                "labels": {
                    "ORGANIZATION": 0.9179188162088394,
                    "ORGANIZATION_MEDICAL_FACILITY": 0.9367475360631943,
                },
            },
            {
                "text": "Arctic Blvd",
                "location": {"stt_idx": 1610, "end_idx": 1621},
                "best_label": "LOCATION_ADDRESS_STREET",
                "labels": {
                    "LOCATION_ADDRESS": 0.784077306588491,
                    "LOCATION": 0.8879159688949585,
                    "LOCATION_ADDRESS_STREET": 0.8508630990982056,
                },
            },
            {
                "text": "7283-1234-5678-1290",
                "location": {"stt_idx": 1666, "end_idx": 1685},
                "best_label": "CREDIT_CARD",
                "labels": {"CREDIT_CARD": 0.9159488298676229},
                "analysis_result": {
                    "subtypes": [],
                    "validation_assertions": [
                        {"provider": "luhn", "status": "unknown"}
                    ],
                },
            },
            {
                "text": "10/23",
                "location": {"stt_idx": 1695, "end_idx": 1700},
                "best_label": "CREDIT_CARD_EXPIRATION",
                "labels": {"CREDIT_CARD_EXPIRATION": 0.8779167930285136},
            },
            {
                "text": "009",
                "location": {"stt_idx": 1709, "end_idx": 1712},
                "best_label": "CVV",
                "labels": {"CVV": 0.939374566078186},
            },
            {
                "text": "Operator",
                "location": {"stt_idx": 1715, "end_idx": 1723},
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.919155478477478},
            },
            {
                "text": "35",
                "location": {"stt_idx": 1855, "end_idx": 1857},
                "best_label": "AGE",
                "labels": {"AGE": 0.9608771204948425},
                "analysis_result": {
                    "formatted": 35,
                    "subtypes": [],
                    "validation_assertions": [],
                },
            },
            {
                "text": "small allergy to dogs",
                "location": {"stt_idx": 1908, "end_idx": 1929},
                "best_label": "CONDITION",
                "labels": {"CONDITION": 0.6666376143693924},
            },
            {
                "text": "Operator",
                "location": {"stt_idx": 1932, "end_idx": 1940},
                "best_label": "OCCUPATION",
                "labels": {"OCCUPATION": 0.9210088849067688},
            },
            {
                "text": "4pm",
                "location": {"stt_idx": 2040, "end_idx": 2043},
                "best_label": "TIME",
                "labels": {"TIME": 0.9443846344947815},
            },
        ],
        "entities_present": True,
        "characters_processed": 2050,
        "languages_detected": {"en": 0.9613739848136902},
    }
]


# process/files/base64 response for a PDF: entity locations are OCR bounding boxes, not text spans
processed_file_base64_response_1 = {
    "processed_file": "JVBERi0xLjMKJZOMi54gUmVwb3J0TGFiIEdlbmVy",
    "processed_text": "Patient [NAME_1] is [AGE_1] years old, born [DOB_1]. Seen by [NAME_MEDICAL_PROFESSIONAL_1] on [DATE_1].",
    "entities": [
        {
            "processed_text": "NAME_1",
            "text": "Jane Doe",
            "location": {
                "page": 1,
                "x0": 0.1201,
                "x1": 0.2104,
                "y0": 0.0512,
                "y1": 0.0698,
            },
            "best_label": "NAME",
            "labels": {"NAME": 0.9312, "NAME_GIVEN": 0.4521, "NAME_FAMILY": 0.4317},
        },
        {
            "processed_text": "AGE_1",
            "text": "42",
            "location": {
                "page": 1,
                "x0": 0.2405,
                "x1": 0.2601,
                "y0": 0.0512,
                "y1": 0.0698,
            },
            "best_label": "AGE",
            "labels": {"AGE": 0.9533},
        },
        {
            "processed_text": "DOB_1",
            "text": "1981-03-14",
            "location": {
                "page": 1,
                "x0": 0.4012,
                "x1": 0.4987,
                "y0": 0.0512,
                "y1": 0.0698,
            },
            "best_label": "DOB",
            "labels": {"DOB": 0.9124, "DATE": 0.8811},
        },
        {
            "processed_text": "NAME_MEDICAL_PROFESSIONAL_1",
            "text": "Dr. Smith",
            "location": {
                "page": 1,
                "x0": 0.1201,
                "x1": 0.2003,
                "y0": 0.0821,
                "y1": 0.1007,
            },
            "best_label": "NAME_MEDICAL_PROFESSIONAL",
            "labels": {"NAME_MEDICAL_PROFESSIONAL": 0.9017, "NAME": 0.8842},
        },
        {
            "processed_text": "DATE_1",
            "text": "2024-06-06",
            "location": {
                "page": 1,
                "x0": 0.2304,
                "x1": 0.3298,
                "y0": 0.0821,
                "y1": 0.1007,
            },
            "best_label": "DATE",
            "labels": {"DATE": 0.9401},
        },
    ],
    "objects": [],
    "entities_present": True,
    "objects_present": False,
    "languages_detected": {"en": 0.9512},
    "audio_duration": None,
    "page_count": 1,
}


address_response_1 = [
    {
        "entities": [
            {
                "text": "123 Fake St, Atlanta, Georgia 40234",
                "location": {"stt_idx": 10, "end_idx": 45},
                "best_label": "LOCATION_ADDRESS",
                "labels": {"LOCATION_ADDRESS": 0.934, "LOCATION": 0.9145},
                "analysis_result": {
                    "subtypes": [
                        {
                            "text": "123 Fake St",
                            "label": "LOCATION_ADDRESS_STREET",
                            "location": {"stt_idx": 10, "end_idx": 21},
                        },
                        {
                            "text": "Atlanta",
                            "label": "LOCATION_CITY",
                            "location": {"stt_idx": 23, "end_idx": 30},
                        },
                        {
                            "text": "Georgia",
                            "label": "LOCATION_STATE",
                            "location": {"stt_idx": 32, "end_idx": 39},
                        },
                        {
                            "text": "40234",
                            "label": "LOCATION_ZIP",
                            "location": {"stt_idx": 40, "end_idx": 45},
                        },
                    ],
                },
            }
        ],
        "entities_present": True,
        "characters_processed": 46,
        "languages_detected": {"en": 0.9512},
    }
]
