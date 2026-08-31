import json
import os


BASE_DIR = os.path.dirname(os.path.dirname(__file__))
CAREERS_FILE = os.path.join(BASE_DIR, "data", "careers.json")


def load_careers():
    with open(CAREERS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def analyze_skill_gap(career_id: str, learner_skills: dict):

    careers = load_careers()

    career = next(
        (career for career in careers if career["id"] == career_id),
        None
    )

    if not career:
        raise ValueError("Career not found")

    gaps = []

    for skill_id, required_level in career["skills"].items():

        current_level = learner_skills.get(skill_id, 0)

        gap = max(required_level - current_level, 0)

        if gap > 0:

            if gap >= 4:
                priority = "High"
            elif gap >= 2:
                priority = "Medium"
            else:
                priority = "Low"

            gaps.append({
                "skill": skill_id,
                "current_level": current_level,
                "required_level": required_level,
                "gap": gap,
                "priority": priority
            })

    gaps.sort(
        key=lambda x: (
            {"High": 3, "Medium": 2, "Low": 1}[x["priority"]],
            x["gap"]
        ),
        reverse=True
    )

    return {
        "career": career["name"],
        "skill_gaps": gaps
    }