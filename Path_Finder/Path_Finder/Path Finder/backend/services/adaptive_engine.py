def analyze_assessment(
    skill_id,
    score,
    current_level
):
    """
    Analyze assessment performance and determine
    the learner's updated mastery and next action.
    """

    if score >= 85:
        performance = "Excellent"

        # Increase mastery
        updated_level = min(
            current_level + 1,
            5
        )

        action = "Advance to the next skill"

    elif score >= 70:
        performance = "Good"

        updated_level = min(
            current_level + 1,
            5
        )

        action = "Continue with the planned roadmap"

    elif score >= 50:
        performance = "Needs Improvement"

        updated_level = current_level

        action = "Complete targeted practice"

    else:
        performance = "Weak"

        updated_level = max(
            current_level - 1,
            0
        )

        action = "Review prerequisites and take a remedial assessment"

    return {
        "skill": skill_id,
        "score": score,
        "performance": performance,
        "previous_level": current_level,
        "updated_level": updated_level,
        "next_action": action
    }
def get_next_action(
    score,
    skill_id,
    roadmap
):
    """
    Determines the learner's next best action.
    """

    if score < 50:

        return {
            "type": "remedial",
            "message": (
                f"Your performance in {skill_id} "
                "indicates a weak foundation. "
                "Review the prerequisites before "
                "continuing."
            )
        }

    elif score < 70:

        return {
            "type": "practice",
            "message": (
                f"Your {skill_id} knowledge is developing. "
                "Complete additional practice before "
                "moving forward."
            )
        }

    elif score < 85:

        return {
            "type": "continue",
            "message": (
                f"You have demonstrated sufficient "
                f"understanding of {skill_id}. "
                "Continue with your roadmap."
            )
        }

    else:

        return {
            "type": "advance",
            "message": (
                f"Excellent performance in {skill_id}! "
                "You are ready to progress to the next "
                "milestone."
            )
        }
def determine_next_best_action(
    score,
    current_skill,
    ordered_skills,
    roadmap
):
    """
    Determines the most useful action for the learner
    based on assessment performance and roadmap position.
    """

    # --------------------------------
    # Weak performance
    # --------------------------------

    if score < 50:

        return {
            "type": "remedial",
            "priority": "high",
            "skill": current_skill,
            "title": f"Strengthen {current_skill}",
            "message": (
                f"Your assessment score was {score}%. "
                f"Review {current_skill} before "
                "moving forward."
            ),
            "actions": [
                "Review learning resources",
                "Complete targeted practice",
                "Take reassessment"
            ]
        }

    # --------------------------------
    # Developing
    # --------------------------------

    if score < 70:

        return {
            "type": "practice",
            "priority": "medium",
            "skill": current_skill,
            "title": f"Practice {current_skill}",
            "message": (
                f"You scored {score}%. "
                f"More practice in {current_skill} "
                "is recommended."
            ),
            "actions": [
                "Complete practice exercises",
                "Build a small project",
                "Retake assessment"
            ]
        }

    # --------------------------------
    # Find next skill
    # --------------------------------

    try:

        current_index = ordered_skills.index(
            current_skill
        )

        next_skill = ordered_skills[
            current_index + 1
        ]

    except (ValueError, IndexError):

        next_skill = None

    # --------------------------------
    # Good performance
    # --------------------------------

    if score < 85:

        if next_skill:

            return {
                "type": "continue",
                "priority": "medium",
                "skill": next_skill,
                "title": f"Start {next_skill}",
                "message": (
                    f"You have demonstrated sufficient "
                    f"understanding of {current_skill}. "
                    f"Your next recommended skill is "
                    f"{next_skill}."
                ),
                "actions": [
                    "Start recommended course",
                    "Complete guided project"
                ]
            }

        return {
            "type": "continue",
            "priority": "medium",
            "skill": current_skill,
            "title": "Continue Learning",
            "message": (
                "Continue with your remaining roadmap."
            ),
            "actions": [
                "Continue current roadmap"
            ]
        }

    # --------------------------------
    # Excellent performance
    # --------------------------------

    if next_skill:

        return {
            "type": "advance",
            "priority": "low",
            "skill": next_skill,
            "title": f"Unlock {next_skill}",
            "message": (
                f"Excellent performance in "
                f"{current_skill}! "
                f"You are ready to move to "
                f"{next_skill}."
            ),
            "actions": [
                "Start next skill",
                "Attempt advanced project"
            ]
        }

    return {
        "type": "complete",
        "priority": "low",
        "skill": current_skill,
        "title": "Career Goal Progressed",
        "message": (
            "You have completed the current "
            "learning path."
        ),
        "actions": [
            "Attempt capstone project",
            "Explore specialization"
        ]
    }