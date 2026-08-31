from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from models.schemas import (
    LearnerProfile,
    AssessmentSubmission
)
from services.skill_gap import analyze_skill_gap
from services.dag_engine import (
    load_skills,
    load_careers,
    build_skill_map,
    get_required_learning_skills,
    build_dependency_graph,
    validate_graph,
    priority_topological_sort
)
from services.recommendation import get_recommendations
from services.adaptive_engine import (
    analyze_assessment,
    get_next_action,
    determine_next_best_action
)
from services.readiness_engine import (
    calculate_readiness,
    get_readiness_level,
    generate_milestones
)


app = FastAPI(
    title="PathFinder API",
    description="AI-powered Career Intelligence and Personalized Skill Navigator",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "message": "PathFinder Backend is running!"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/skill-gap")
def skill_gap(profile: LearnerProfile):

    try:
        result = analyze_skill_gap(
            profile.career,
            profile.skills
        )

        return result

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )

@app.post("/roadmap")
def generate_roadmap(profile: LearnerProfile):

    try:

        # --------------------------------
        # 1. Load skills
        # --------------------------------

        skills = load_skills()

        skill_map = build_skill_map(
            skills
        )

        # --------------------------------
        # 2. Find career
        # --------------------------------

        careers = load_careers()

        career = next(
            (
                career
                for career in careers
                if career["id"] == profile.career
            ),
            None
        )

        if not career:

            raise HTTPException(
                status_code=404,
                detail="Career not found"
            )

        # --------------------------------
        # 3. Find skill gaps
        # --------------------------------

        gap_result = analyze_skill_gap(
            profile.career,
            profile.skills
        )

        target_skills = [
            gap["skill"]
            for gap in gap_result["skill_gaps"]
        ]

        # --------------------------------
        # 4. Resolve prerequisites
        # --------------------------------

        learning_skills = (
            get_required_learning_skills(
                target_skills,
                profile.skills,
                skill_map
            )
        )

        # --------------------------------
        # 5. Build DAG
        # --------------------------------

        graph = build_dependency_graph(
            learning_skills,
            skill_map
        )

        validate_graph(graph)

        # --------------------------------
        # 6. Priority ordering
        # --------------------------------

        ordered_skills = (
            priority_topological_sort(
                graph,
                career["skills"],
                profile.skills,
                skill_map
            )
        )

        # --------------------------------
        # 7. Attach resources,
        #    projects and assessments
        # --------------------------------

        roadmap = get_recommendations(
            ordered_skills
        )
        readiness = calculate_readiness(
            career["skills"],
            profile.skills,
            roadmap
        )

        readiness["level"] = get_readiness_level(
            readiness["overall_score"]
        )

        milestones = generate_milestones(
            ordered_skills,
            profile.skills,
            skill_map
        )

        # --------------------------------
        # 8. Return roadmap
        # --------------------------------

        return {
    "career": career["name"],

    "skill_gaps": gap_result[
        "skill_gaps"
    ],

    "ordered_skills": ordered_skills,

    "readiness": readiness,

    "milestones": milestones,

    "roadmap": roadmap
}

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
@app.post("/assessment/submit")
def submit_assessment(
    submission: AssessmentSubmission
):

    # --------------------------------
    # 1. Get current skill level
    # --------------------------------

    current_level = submission.skills.get(
        submission.skill,
        0
    )

    # --------------------------------
    # 2. Analyze assessment
    # --------------------------------

    analysis = analyze_assessment(
        submission.skill,
        submission.score,
        current_level
    )

    # --------------------------------
    # 3. Update learner skills
    # --------------------------------

    updated_skills = submission.skills.copy()

    updated_skills[
        submission.skill
    ] = analysis["updated_level"]

    # --------------------------------
    # 4. Determine next action
    # --------------------------------

    next_action = get_next_action(
        submission.score,
        submission.skill,
        []
    )

    # --------------------------------
    # 5. Load skills
    # --------------------------------

    skills = load_skills()

    skill_map = build_skill_map(
        skills
    )

    # --------------------------------
    # 6. Find career
    # --------------------------------

    careers = load_careers()

    career = next(
        (
            career
            for career in careers
            if career["id"] == submission.career
        ),
        None
    )

    if not career:

        raise HTTPException(
            status_code=404,
            detail="Career not found"
        )

    # --------------------------------
    # 7. Recalculate skill gaps
    # --------------------------------

    gap_result = analyze_skill_gap(
        submission.career,
        updated_skills
    )

    # --------------------------------
    # 8. Get target skills
    # --------------------------------

    target_skills = [
        gap["skill"]
        for gap in gap_result["skill_gaps"]
    ]

    # --------------------------------
    # 9. Resolve prerequisites
    # --------------------------------

    learning_skills = (
        get_required_learning_skills(
            target_skills,
            updated_skills,
            skill_map
        )
    )

    # --------------------------------
    # 10. Build new DAG
    # --------------------------------

    graph = build_dependency_graph(
        learning_skills,
        skill_map
    )

    validate_graph(graph)

    # --------------------------------
    # 11. Generate new priority order
    # --------------------------------

    ordered_skills = (
        priority_topological_sort(
            graph,
            career["skills"],
            updated_skills,
            skill_map
        )
    )

    # --------------------------------
    # 12. Generate updated roadmap
    # --------------------------------

    roadmap = get_recommendations(
        ordered_skills
    )

    # --------------------------------
    # 13. Determine next best action
    # --------------------------------

    next_best_action = determine_next_best_action(
        submission.score,
        submission.skill,
        ordered_skills,
        roadmap
    )

    # --------------------------------
    # 14. Calculate readiness
    # --------------------------------

    readiness = calculate_readiness(
        career["skills"],
        updated_skills,
        roadmap
    )

    readiness["level"] = get_readiness_level(
        readiness["overall_score"]
    )

    # --------------------------------
    # 15. Generate milestones
    # --------------------------------

    milestones = generate_milestones(
        ordered_skills,
        updated_skills,
        skill_map
    )

    # --------------------------------
    # 16. Return adaptive result
    # --------------------------------

    return {

        "assessment": analysis,

        "updated_skills": updated_skills,

        "skill_gaps": gap_result[
            "skill_gaps"
        ],

        "next_action": next_action,

        "next_best_action": next_best_action,

        "readiness": readiness,

        "milestones": milestones,

        "updated_roadmap": roadmap
    }