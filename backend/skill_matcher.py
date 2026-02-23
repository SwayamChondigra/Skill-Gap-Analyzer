def normalize(skills):
    return [s.lower().strip() for s in skills]


def analyze_skills(user_skills, job_skills):
    user = normalize(user_skills)

    main_skills = job_skills.get("main", [])
    optional_skills = job_skills.get("optional", [])

    main_norm = normalize(main_skills)
    opt_norm = normalize(optional_skills)

    matched_main = [s for s in main_norm if s in user]
    matched_optional = [s for s in opt_norm if s in user]

    missing_main = [s for s in main_norm if s not in user]
    missing_optional = [s for s in opt_norm if s not in user]

    # Weights
    MAIN_WEIGHT = 2
    OPTIONAL_WEIGHT = 1

    obtained_score = (
        len(matched_main) * MAIN_WEIGHT +
        len(matched_optional) * OPTIONAL_WEIGHT
    )

    total_score = (
        len(main_norm) * MAIN_WEIGHT +
        len(opt_norm) * OPTIONAL_WEIGHT
    )

    percentage = int((obtained_score / total_score) * 100)

    return {
        "matched_main": matched_main,
        "matched_optional": matched_optional,
        "missing_main": missing_main,
        "missing_optional": missing_optional,
        "percentage": percentage
    }
