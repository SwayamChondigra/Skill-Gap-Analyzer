ROADMAPS = {
    "React": [
        "Learn JavaScript ES6",
        "Understand JSX & Components",
        "Learn Props & State",
        "Hooks (useState, useEffect)",
        "Build a mini project"
    ],
    "API": [
        "Learn REST basics",
        "HTTP methods",
        "Use Postman",
        "Integrate APIs in projects"
    ],
    "SQL": [
        "Learn SELECT queries",
        "JOIN operations",
        "Subqueries",
        "Practice on real datasets"
    ]
}

def generate_roadmap(missing_skills):
    roadmap = {}
    for skill in missing_skills:
        roadmap[skill] = ROADMAPS.get(
            skill,
            ["Learn basics", "Practice", "Build a project"]
        )
    return roadmap
