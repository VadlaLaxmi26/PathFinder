def calculate_readiness(
    career_skills,
    learner_skills,
    roadmap,
    assessment_scores=None
):
    """
    Calculates an overall career readiness score.

    Components:
    - Skill mastery
    - Learning progress
    - Assessment performance
    """

    if assessment_scores is None:
        assessment_scores = {}

    total_required = len(career_skills)

    if total_required == 0:
        return {
            "overall_score": 0,
            "skill_score": 0,
            "assessment_score": 0,
            "progress_score": 0
        }

    # --------------------------------
    # 1. Skill mastery score
    # --------------------------------

    skill_points = 0

    for skill_id, required_level in career_skills.items():

        current_level = learner_skills.get(
            skill_id,
            0
        )

        mastery_ratio = min(
            current_level / required_level,
            1
        ) if required_level > 0 else 0

        skill_points += mastery_ratio

    skill_score = (
        skill_points / total_required
    ) * 100

    # --------------------------------
    # 2. Assessment score
    # --------------------------------

    if assessment_scores:

        assessment_score = (
            sum(assessment_scores.values())
            / len(assessment_scores)
        )

    else:
        assessment_score = 0

    # --------------------------------
    # 3. Learning progress
    # --------------------------------

    completed_skills = 0

    for skill_id in career_skills:

        current_level = learner_skills.get(
            skill_id,
            0
        )

        if current_level >= 4:
            completed_skills += 1

    progress_score = (
        completed_skills / total_required
    ) * 100

    # --------------------------------
    # 4. Overall readiness
    # --------------------------------

    if assessment_scores:

        overall_score = (
            skill_score * 0.50
            + assessment_score * 0.30
            + progress_score * 0.20
        )

    else:

        overall_score = (
            skill_score * 0.70
            + progress_score * 0.30
        )

    return {
        "overall_score": round(
            overall_score,
            2
        ),
        "skill_score": round(
            skill_score,
            2
        ),
        "assessment_score": round(
            assessment_score,
            2
        ),
        "progress_score": round(
            progress_score,
            2
        )
    }
def get_readiness_level(score):

    if score >= 85:

        return "Job Ready"

    elif score >= 70:

        return "Nearly Ready"

    elif score >= 50:

        return "Developing"

    else:

        return "Foundation Stage"
def generate_milestones(
    ordered_skills,
    learner_skills,
    skill_map
):
    """
    Groups the learning roadmap into milestones.
    """

    milestones = []

    for index, skill_id in enumerate(
        ordered_skills,
        start=1
    ):

        skill = skill_map[skill_id]

        current_level = learner_skills.get(
            skill_id,
            0
        )

        if current_level >= 4:

            status = "completed"

        elif current_level > 0:

            status = "in_progress"

        else:

            status = "not_started"

        milestones.append({

            "milestone": index,

            "skill_id": skill_id,

            "skill": skill["name"],

            "category": skill.get(
                "category",
                "General"
            ),

            "difficulty": skill.get(
                "difficulty",
                "Intermediate"
            ),

            "estimated_hours": skill.get(
                "estimated_hours",
                10
            ),

            "status": status

        })

    return milestones