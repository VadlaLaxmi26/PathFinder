import json
import os


BASE_DIR = os.path.dirname(
    os.path.dirname(__file__)
)

RESOURCES_FILE = os.path.join(
    BASE_DIR,
    "data",
    "resources.json"
)

PROJECTS_FILE = os.path.join(
    BASE_DIR,
    "data",
    "projects.json"
)

ASSESSMENTS_FILE = os.path.join(
    BASE_DIR,
    "data",
    "assessments.json"
)


def load_json(file_path):

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def get_recommendations(
    ordered_skills
):

    resources = load_json(
        RESOURCES_FILE
    )

    projects = load_json(
        PROJECTS_FILE
    )

    assessments = load_json(
        ASSESSMENTS_FILE
    )

    roadmap = []

    for step, skill_id in enumerate(
        ordered_skills,
        start=1
    ):

        skill_resources = [
            resource
            for resource in resources
            if resource["skill"] == skill_id
        ]

        skill_projects = [
            project
            for project in projects
            if project["skill"] == skill_id
        ]

        skill_assessments = [
            assessment
            for assessment in assessments
            if assessment["skill"] == skill_id
        ]

        roadmap.append({
            "step": step,
            "skill": skill_id,
            "resources": skill_resources,
            "projects": skill_projects,
            "assessments": skill_assessments
        })

    return roadmap