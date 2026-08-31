import json
import os
import networkx as nx


# -----------------------------
# FILE PATHS
# -----------------------------

BASE_DIR = os.path.dirname(
    os.path.dirname(__file__)
)

SKILLS_FILE = os.path.join(
    BASE_DIR,
    "data",
    "skills.json"
)

CAREERS_FILE = os.path.join(
    BASE_DIR,
    "data",
    "careers.json"
)


# -----------------------------
# LOAD DATA
# -----------------------------

def load_skills():

    with open(
        SKILLS_FILE,
        "r",
        encoding="utf-8"
    ) as file:
        return json.load(file)


def load_careers():

    with open(
        CAREERS_FILE,
        "r",
        encoding="utf-8"
    ) as file:
        return json.load(file)


# -----------------------------
# SKILL MAP
# -----------------------------

def build_skill_map(skills):

    return {
        skill["id"]: skill
        for skill in skills
    }


# -----------------------------
# RECURSIVE PREREQUISITES
# -----------------------------

def resolve_prerequisites(
    skill_id,
    skill_map,
    learner_skills,
    collected=None
):

    if collected is None:
        collected = set()

    if skill_id not in skill_map:
        return collected

    current_level = learner_skills.get(
        skill_id,
        0
    )

    if current_level >= 4:
        return collected

    skill = skill_map[skill_id]

    for prerequisite in skill.get(
        "prerequisites",
        []
    ):

        prerequisite_level = learner_skills.get(
            prerequisite,
            0
        )

        if prerequisite_level < 4:

            collected.add(prerequisite)

            resolve_prerequisites(
                prerequisite,
                skill_map,
                learner_skills,
                collected
            )

    return collected


# -----------------------------
# REQUIRED LEARNING SKILLS
# -----------------------------

def get_required_learning_skills(
    target_skills,
    learner_skills,
    skill_map
):

    required = set()

    for skill_id in target_skills:

        if skill_id not in skill_map:
            continue

        current_level = learner_skills.get(
            skill_id,
            0
        )

        if current_level < 4:

            required.add(skill_id)

            prerequisites = resolve_prerequisites(
                skill_id,
                skill_map,
                learner_skills
            )

            required.update(prerequisites)

    return required


# -----------------------------
# BUILD DAG
# -----------------------------

def build_dependency_graph(
    learning_skills,
    skill_map
):

    graph = nx.DiGraph()

    for skill_id in learning_skills:

        graph.add_node(skill_id)

    for skill_id in learning_skills:

        skill = skill_map[skill_id]

        for prerequisite in skill.get(
            "prerequisites",
            []
        ):

            if prerequisite in learning_skills:

                graph.add_edge(
                    prerequisite,
                    skill_id
                )

    return graph


# -----------------------------
# VALIDATE DAG
# -----------------------------

def validate_graph(graph):

    if not nx.is_directed_acyclic_graph(graph):

        raise ValueError(
            "Invalid skill graph: dependency cycle detected."
        )

    return True


# -----------------------------
# DEPENDENCY DEPTH
# -----------------------------

def calculate_dependency_depth(graph):

    depths = {}

    for node in nx.topological_sort(graph):

        predecessors = list(
            graph.predecessors(node)
        )

        if not predecessors:

            depths[node] = 0

        else:

            depths[node] = (
                max(
                    depths[parent]
                    for parent in predecessors
                ) + 1
            )

    return depths


# -----------------------------
# PRIORITY CALCULATION
# -----------------------------

def calculate_priority(
    skill_id,
    career_skills,
    learner_skills,
    skill_map,
    dependency_depth
):

    required_level = career_skills.get(
        skill_id,
        0
    )

    current_level = learner_skills.get(
        skill_id,
        0
    )

    gap = max(
        required_level - current_level,
        0
    )

    difficulty = skill_map[
        skill_id
    ].get(
        "difficulty",
        "Intermediate"
    )

    difficulty_bonus = {
        "Beginner": 0,
        "Intermediate": 1,
        "Advanced": 2
    }.get(
        difficulty,
        0
    )

    depth = dependency_depth.get(
        skill_id,
        0
    )

    priority = (
        gap * 2
        + required_level
        + difficulty_bonus
        - depth * 0.5
    )

    return priority


# -----------------------------
# PRIORITY TOPOLOGICAL SORT
# -----------------------------

def priority_topological_sort(
    graph,
    career_skills,
    learner_skills,
    skill_map
):

    graph = graph.copy()

    ordered = []

    dependency_depth = calculate_dependency_depth(
        graph
    )

    while graph.nodes:

        available = [
            node
            for node in graph.nodes
            if graph.in_degree(node) == 0
        ]

        if not available:

            raise ValueError(
                "Unable to generate roadmap. "
                "Dependency cycle detected."
            )

        available.sort(
            key=lambda skill_id:
            calculate_priority(
                skill_id,
                career_skills,
                learner_skills,
                skill_map,
                dependency_depth
            ),
            reverse=True
        )

        selected = available[0]

        ordered.append(selected)

        graph.remove_node(selected)

    return ordered


# ==================================================
# TESTING
# ==================================================

if __name__ == "__main__":

    skills = load_skills()

    skill_map = build_skill_map(
        skills
    )

    learner_skills = {
        "python": 5,
        "machine_learning": 4
    }

    target_skills = [
        "rag"
    ]

    learning_skills = get_required_learning_skills(
        target_skills,
        learner_skills,
        skill_map
    )

    print("\nSkills learner needs:")

    for skill in learning_skills:

        print(skill)

    graph = build_dependency_graph(
        learning_skills,
        skill_map
    )

    validate_graph(graph)

    print("\nGraph edges:")

    for edge in graph.edges():

        print(edge)

    # Load career
    careers = load_careers()

    career = next(
        career
        for career in careers
        if career["id"] == "ai_engineer"
    )

    career_skills = career["skills"]

    # ----------------------------------
    # DEPENDENCY DEPTH
    # ----------------------------------

    dependency_depth = calculate_dependency_depth(
        graph
    )

    # ----------------------------------
    # PRIORITY ORDER
    # ----------------------------------

    ordered_skills = priority_topological_sort(
        graph,
        career_skills,
        learner_skills,
        skill_map
    )

    print("\nDependency depth:")

    for skill_id, depth in dependency_depth.items():

        print(
            skill_map[skill_id]["name"],
            "->",
            depth
        )

    print("\nPriority-based learning order:")

    for index, skill_id in enumerate(
        ordered_skills,
        start=1
    ):

        priority = calculate_priority(
            skill_id,
            career_skills,
            learner_skills,
            skill_map,
            dependency_depth
        )

        print(
            index,
            "->",
            skill_map[skill_id]["name"],
            "| Priority:",
            round(priority, 2)
        )