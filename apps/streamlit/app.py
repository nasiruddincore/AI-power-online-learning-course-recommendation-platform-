import os
from typing import Any
import requests
import streamlit as st

st.set_page_config(
    page_title="Course Recommender & Analytics Lab",
    page_icon="🎓",
    layout="wide",
)

DEFAULT_API_URL = os.getenv("API_URL", "http://localhost:3001")
DEFAULT_RECO_URL = os.getenv("RECO_URL", "http://localhost:8000")

ALL_SKILLS = [
    "Python",
    "FastAPI",
    "PostgreSQL",
    "Docker",
    "Recommender Systems",
    "React",
    "TypeScript",
    "Machine Learning",
]

STUDENT_PROFILES: dict[str, dict[str, Any]] = {
    "student-demo-1 (Aarav — Python Starter)": {
        "user_id": "student-demo-1",
        "role": "AI / Backend Track",
        "accent": "#2563EB",
        "current_skills": ["Python"],
        "target_skills": ["FastAPI", "PostgreSQL", "Docker", "Recommender Systems"],
        "history": ["course-python-ml"],
    },
    "student-ml-2 (Meera — Data & ML Explorer)": {
        "user_id": "student-ml-2",
        "role": "Applied ML Track",
        "accent": "#7C3AED",
        "current_skills": ["Python", "Machine Learning"],
        "target_skills": ["Recommender Systems", "FastAPI", "PostgreSQL"],
        "history": ["course-python-ml", "course-reco-systems"],
    },
    "student-backend-3 (Rohan — API & DB Builder)": {
        "user_id": "student-backend-3",
        "role": "Backend Systems Track",
        "accent": "#059669",
        "current_skills": ["TypeScript", "PostgreSQL"],
        "target_skills": ["FastAPI", "Docker", "Recommender Systems"],
        "history": ["course-postgres-prisma"],
    },
    "student-devops-4 (Ananya — Cloud & Containers)": {
        "user_id": "student-devops-4",
        "role": "Platform & Infra Track",
        "accent": "#D97706",
        "current_skills": ["Docker", "Python"],
        "target_skills": ["PostgreSQL", "FastAPI", "Machine Learning"],
        "history": ["course-docker-microservices"],
    },
    "student-frontend-5 (Kabir — Full-Stack Learner)": {
        "user_id": "student-frontend-5",
        "role": "Full-Stack Track",
        "accent": "#DB2777",
        "current_skills": ["React", "TypeScript"],
        "target_skills": ["Python", "FastAPI", "PostgreSQL", "Docker"],
        "history": ["course-postgres-prisma", "course-docker-microservices"],
    },
}

CATALOG_COURSES: dict[str, dict[str, Any]] = {
    "course-python-ml": {
        "id": "course-python-ml",
        "title": "Applied Python & Machine Learning Foundations",
        "subtitle": "Vectors, similarity search, and model evaluation",
        "description": "Learn NumPy, pandas, scikit-learn, TF-IDF similarity, and evaluation metrics.",
        "level": "BEGINNER",
        "skills": ["Python", "Machine Learning"],
        "tags": ["python", "ml", "tfidf", "data-science"],
        "duration": "4.5 hrs",
        "rating": "4.8 ★",
        "color_start": "#2563EB",
        "color_end": "#06B6D4",
    },
    "course-reco-systems": {
        "id": "course-reco-systems",
        "title": "Building Hybrid Course & Product Recommenders",
        "subtitle": "Content-based, co-occurrence, and skill-gap ranking",
        "description": "Design hybrid recommenders combining TF-IDF item similarity, co-occurrence, and skill gaps.",
        "level": "INTERMEDIATE",
        "skills": ["Recommender Systems", "FastAPI", "Python"],
        "tags": ["recommender", "fastapi", "python", "ranking"],
        "duration": "6.0 hrs",
        "rating": "4.9 ★",
        "color_start": "#7C3AED",
        "color_end": "#EC4899",
    },
    "course-postgres-prisma": {
        "id": "course-postgres-prisma",
        "title": "PostgreSQL Modeling & Prisma Performance",
        "subtitle": "Indexes, transactions, and clean relational schemas",
        "description": "Master relational modeling, composite indexes, foreign keys, and query performance in Postgres.",
        "level": "INTERMEDIATE",
        "skills": ["PostgreSQL", "TypeScript"],
        "tags": ["postgresql", "prisma", "sql", "backend"],
        "duration": "5.0 hrs",
        "rating": "4.7 ★",
        "color_start": "#059669",
        "color_end": "#14B8A6",
    },
    "course-docker-microservices": {
        "id": "course-docker-microservices",
        "title": "Dockerizing Multi-Service APIs & Workers",
        "subtitle": "Containers, healthchecks, and local orchestration",
        "description": "Package Node, Python, Redis, and search services cleanly with Docker Compose.",
        "level": "INTERMEDIATE",
        "skills": ["Docker", "FastAPI"],
        "tags": ["docker", "containers", "devops", "microservices"],
        "duration": "5.5 hrs",
        "rating": "4.8 ★",
        "color_start": "#D97706",
        "color_end": "#F97316",
    },
    "course-react-ts-ui": {
        "id": "course-react-ts-ui",
        "title": "Modern React & TypeScript Learning Interfaces",
        "subtitle": "Component state, filters, and responsive dashboards",
        "description": "Build clean, typed learning dashboards, course catalogs, and quiz flows with React and TypeScript.",
        "level": "BEGINNER",
        "skills": ["React", "TypeScript"],
        "tags": ["react", "typescript", "frontend", "ui"],
        "duration": "4.0 hrs",
        "rating": "4.7 ★",
        "color_start": "#E11D48",
        "color_end": "#F59E0B",
    },
}

# Multi-color styling across hero, cards, tabs, and pills
st.markdown(
    """
    <style>
      .hero-banner {
        background: linear-gradient(120deg, #1E3A8A 0%, #6D28D9 48%, #DB2777 100%);
        padding: 1.5rem 1.8rem;
        border-radius: 16px;
        color: #FFFFFF;
        margin-bottom: 1.1rem;
        box-shadow: 0 10px 25px rgba(30, 58, 138, 0.18);
      }
      .hero-banner h1 {
        color: #FFFFFF !important;
        margin: 0 0 0.35rem 0;
        font-size: 1.9rem;
      }
      .hero-banner p {
        color: #F3E8FF;
        margin: 0;
        font-size: 0.98rem;
      }
      .kpi-card {
        border-radius: 14px;
        padding: 0.95rem 1.1rem;
        color: #FFFFFF;
        margin-bottom: 0.5rem;
        box-shadow: 0 6px 16px rgba(15, 23, 42, 0.08);
      }
      .kpi-blue { background: linear-gradient(135deg, #2563EB, #0EA5E9); }
      .kpi-purple { background: linear-gradient(135deg, #7C3AED, #A855F7); }
      .kpi-emerald { background: linear-gradient(135deg, #059669, #10B981); }
      .kpi-amber { background: linear-gradient(135deg, #D97706, #F59E0B); }
      .kpi-label { font-size: 0.78rem; opacity: 0.92; text-transform: uppercase; letter-spacing: 0.04em; }
      .kpi-value { font-size: 1.45rem; font-weight: 700; margin-top: 0.15rem; }

      .course-card {
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        overflow: hidden;
        background: #FFFFFF;
        margin-bottom: 1rem;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.06);
      }
      .course-top-strip {
        padding: 0.75rem 1rem;
        color: #FFFFFF;
        font-weight: 700;
        display: flex;
        justify-content: space-between;
        align-items: center;
      }
      .course-body {
        padding: 0.9rem 1rem 1rem 1rem;
        color: #1E293B;
      }
      .pill {
        display: inline-block;
        padding: 0.2rem 0.6rem;
        border-radius: 999px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-right: 0.35rem;
        margin-bottom: 0.35rem;
      }
      .pill-skill { background: #EEF2FF; color: #3730A3; border: 1px solid #C7D2FE; }
      .pill-gap { background: #FEF2F2; color: #991B1B; border: 1px solid #FECACA; }
      .pill-covered { background: #ECFDF5; color: #065F46; border: 1px solid #A7F3D0; }
      .pill-tag { background: #FDF4FF; color: #86198F; border: 1px solid #F5D0FE; }

      div[data-testid="stTabs"] button[role="tab"] {
        font-weight: 600;
        border-radius: 8px 8px 0 0;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

# Initialize session state for simulated events & profile selection
if "sim_events" not in st.session_state:
    st.session_state.sim_events = [
        {"userId": "student-demo-1", "courseId": "course-python-ml", "event": "VIEW"},
        {"userId": "student-demo-1", "courseId": "course-python-ml", "event": "ENROLL"},
        {"userId": "student-ml-2", "courseId": "course-python-ml", "event": "FINISH_LESSON"},
        {"userId": "student-ml-2", "courseId": "course-reco-systems", "event": "ENROLL"},
        {"userId": "student-backend-3", "courseId": "course-postgres-prisma", "event": "ENROLL"},
        {"userId": "student-devops-4", "courseId": "course-docker-microservices", "event": "QUIZ_PASS"},
        {"userId": "student-frontend-5", "courseId": "course-react-ts-ui", "event": "ENROLL"},
    ]

if "last_profile_key" not in st.session_state:
    st.session_state.last_profile_key = ""


def render_course_card(course_id: str, rank: int | None = None, reason: str | None = None) -> None:
    c = CATALOG_COURSES.get(
        course_id,
        {
            "id": course_id,
            "title": course_id.replace("-", " ").title(),
            "subtitle": "Course item returned by recommender engine",
            "description": "Sync your catalog with FastAPI /_load to attach full metadata.",
            "level": "INTERMEDIATE",
            "skills": ["Python"],
            "tags": ["course"],
            "duration": "4.0 hrs",
            "rating": "4.7 ★",
            "color_start": "#0F172A",
            "color_end": "#475569",
        },
    )
    rank_prefix = f"#{rank} • " if rank is not None else ""
    skills_html = "".join(f'<span class="pill pill-skill">{s}</span>' for s in c.get("skills", []))
    tags_html = "".join(f'<span class="pill pill-tag">#{t}</span>' for t in c.get("tags", []))
    reason_block = (
        f'<div style="margin-top:0.5rem;font-size:0.82rem;color:#475569;"><strong>Why recommended:</strong> {reason}</div>'
        if reason
        else ""
    )

    st.markdown(
        f"""
        <div class="course-card">
          <div class="course-top-strip" style="background: linear-gradient(90deg, {c['color_start']}, {c['color_end']});">
            <span>{rank_prefix}{c['title']}</span>
            <span style="font-size:0.8rem;background:rgba(255,255,255,0.2);padding:0.15rem 0.55rem;border-radius:999px;">
              {c['level']} • {c['rating']}
            </span>
          </div>
          <div class="course-body">
            <div style="font-weight:600;font-size:0.9rem;color:#334155;margin-bottom:0.25rem;">{c['subtitle']}</div>
            <div style="font-size:0.86rem;color:#475569;margin-bottom:0.65rem;">{c['description']}</div>
            <div>{skills_html}</div>
            <div style="margin-top:0.25rem;">{tags_html}</div>
            <div style="margin-top:0.45rem;font-size:0.78rem;color:#64748B;">
              ID: <code>{c['id']}</code> • Duration: <strong>{c['duration']}</strong>
            </div>
            {reason_block}
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def sync_to_reco(reco_url: str) -> tuple[bool, str]:
    courses_payload = [
        {
            "id": c["id"],
            "title": c["title"],
            "subtitle": c["subtitle"],
            "description": c["description"],
            "level": c["level"],
            "tags": c["tags"],
            "skills": c["skills"],
        }
        for c in CATALOG_COURSES.values()
    ]
    try:
        resp = requests.post(
            f"{reco_url.rstrip('/')}/_load",
            json={"courses": courses_payload, "events": st.session_state.sim_events},
            timeout=10,
        )
        resp.raise_for_status()
        return True, f"Synced {len(courses_payload)} courses & {len(st.session_state.sim_events)} events to FastAPI."
    except Exception as exc:
        return False, f"Sync failed: {exc}"


# Sidebar: Connections, Student IDs & Skills
with st.sidebar:
    st.markdown("### 🔌 Connection Settings")
    reco_endpoint = st.text_input("Recommender URL", value=DEFAULT_RECO_URL)
    api_endpoint = st.text_input("LMS API URL", value=DEFAULT_API_URL)

    st.divider()
    st.markdown("### 👤 Student Profile & IDs")
    profile_choice = st.selectbox(
        "Select Learner Profile",
        options=list(STUDENT_PROFILES.keys()) + ["Custom Student ID"],
        index=0,
    )

    if profile_choice == "Custom Student ID":
        user_id = st.text_input("Custom User ID", value="student-custom-99")
        default_curr = ["Python"]
        default_targ = ["FastAPI", "PostgreSQL", "Docker"]
    else:
        prof = STUDENT_PROFILES[profile_choice]
        user_id = st.text_input("Active User ID", value=prof["user_id"], key=f"uid_{profile_choice}")
        default_curr = prof["current_skills"]
        default_targ = prof["target_skills"]
        st.caption(f"Track: **{prof['role']}**")

    user_skills = st.multiselect(
        "Current Skills",
        options=ALL_SKILLS,
        default=default_curr,
        key=f"curr_{profile_choice}",
    )
    target_skills = st.multiselect(
        "Target Career Skills",
        options=ALL_SKILLS,
        default=default_targ,
        key=f"targ_{profile_choice}",
    )

    st.divider()
    st.markdown("### ⚡ Recommender Sync")
    if st.button("Push Catalog & Events to /_load", use_container_width=True):
        ok, msg = sync_to_reco(reco_endpoint)
        if ok:
            st.success(msg)
        else:
            st.warning(msg)

# Hero Header
st.markdown(
    """
    <div class="hero-banner">
      <h1>🎓 Course Recommendation & Simulation Studio</h1>
      <p>Explore personalized feeds, course similarity, skill-gap roadmaps, and multi-student learning journeys with TF-IDF + co-occurrence hybrid intelligence.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Multi-color KPI Row
k1, k2, k3, k4 = st.columns(4)
missing_preview = sorted(set(s.lower() for s in target_skills) - set(s.lower() for s in user_skills))
with k1:
    st.markdown(
        f'<div class="kpi-card kpi-blue"><div class="kpi-label">Active Student</div><div class="kpi-value">{user_id}</div></div>',
        unsafe_allow_html=True,
    )
with k2:
    st.markdown(
        f'<div class="kpi-card kpi-purple"><div class="kpi-label">Catalog Courses</div><div class="kpi-value">{len(CATALOG_COURSES)}</div></div>',
        unsafe_allow_html=True,
    )
with k3:
    st.markdown(
        f'<div class="kpi-card kpi-emerald"><div class="kpi-label">Current Skills</div><div class="kpi-value">{len(user_skills)}</div></div>',
        unsafe_allow_html=True,
    )
with k4:
    st.markdown(
        f'<div class="kpi-card kpi-amber"><div class="kpi-label">Skill Gaps Found</div><div class="kpi-value">{len(missing_preview)}</div></div>',
        unsafe_allow_html=True,
    )

tab_feed, tab_similar, tab_skillgap, tab_catalog = st.tabs(
    ["✨ For You Feed", "🔗 Similar Courses", "🎯 Skill-Gap Analyzer", "📚 Courses & Event Simulator"]
)

# TAB 1: Personalized For You Feed
with tab_feed:
    st.markdown("### Personalized User Recommendations")
    st.caption("Combines content similarity on a learner's course history with cross-learner co-occurrence and cold-start popularity.")

    col_ctrl1, col_ctrl2 = st.columns([2, 1])
    with col_ctrl1:
        top_k = st.slider("Number of recommendations (k)", min_value=1, max_value=10, value=4, key="k_user")
    with col_ctrl2:
        show_json_feed = st.toggle("Show Raw JSON", value=False, key="json_feed")

    if st.button("Fetch User Recommendations", type="primary", key="btn_user_rec"):
        try:
            resp = requests.get(
                f"{reco_endpoint.rstrip('/')}/recommend/user",
                params={"user_id": user_id, "k": top_k},
                timeout=10,
            )
            resp.raise_for_status()
            data = resp.json()
            items = data.get("items", [])
            strategy = data.get("strategy", "hybrid")

            st.success(f"Returned **{len(items)}** courses for `{user_id}` using strategy: `{strategy}`")

            grid_cols = st.columns(2)
            for idx, cid in enumerate(items):
                with grid_cols[idx % 2]:
                    render_course_card(
                        cid,
                        rank=idx + 1,
                        reason=f"Matched via {strategy} for learner '{user_id}'",
                    )

            if show_json_feed:
                st.json(data)
        except Exception as exc:
            st.error(f"Could not reach recommender service: {exc}")

# TAB 2: Similar Courses
with tab_similar:
    st.markdown("### Similar Courses (Content TF-IDF + Co-occurrence)")
    st.caption("Discover courses closely related to a reference course by topics, skills, tags, and co-enrollment patterns.")

    course_options = {f"{v['title']} ({k})": k for k, v in CATALOG_COURSES.items()}
    c_sel1, c_sel2, c_sel3 = st.columns([2, 1, 1])
    with c_sel1:
        selected_label = st.selectbox("Select Reference Course", options=list(course_options.keys()))
        seed_course_id = course_options[selected_label]
    with c_sel2:
        sim_k = st.slider("Similar items (k)", min_value=1, max_value=8, value=4, key="k_sim")
    with c_sel3:
        show_json_sim = st.toggle("Show Raw JSON", value=False, key="json_sim")

    st.markdown("#### Reference Course Details")
    render_course_card(seed_course_id, reason="Selected reference course")

    if st.button("Find Similar Courses", type="primary", key="btn_sim_rec"):
        try:
            resp = requests.get(
                f"{reco_endpoint.rstrip('/')}/recommend/similar",
                params={"course_id": seed_course_id, "k": sim_k},
                timeout=10,
            )
            resp.raise_for_status()
            data = resp.json()
            sim_items = data.get("items", [])

            st.success(f"Found **{len(sim_items)}** similar courses for `{seed_course_id}`")
            sim_cols = st.columns(2)
            for idx, cid in enumerate(sim_items):
                with sim_cols[idx % 2]:
                    render_course_card(
                        cid,
                        rank=idx + 1,
                        reason=f"Content + co-occurrence match to '{CATALOG_COURSES.get(seed_course_id, {}).get('title', seed_course_id)}'",
                    )

            if show_json_sim:
                st.json(data)
        except Exception as exc:
            st.error(f"Could not fetch similar courses: {exc}")

# TAB 3: Skill-Gap Analyzer
with tab_skillgap:
    st.markdown("### Skill-Gap Analyzer & Learning Path")
    st.caption("Compare a student's current skills against target role skills to highlight missing competencies and prioritize courses.")

    target_lower = {s.lower(): s for s in target_skills}
    current_lower = {s.lower() for s in user_skills}
    covered_list = [orig for low, orig in target_lower.items() if low in current_lower]
    missing_list = [orig for low, orig in target_lower.items() if low not in current_lower]

    left_badge, right_badge = st.columns(2)
    with left_badge:
        st.markdown("**✅ Already Covered Target Skills**")
        if covered_list:
            st.markdown(
                "".join(f'<span class="pill pill-covered">{s}</span>' for s in covered_list),
                unsafe_allow_html=True,
            )
        else:
            st.info("No target skills marked as covered yet.")

    with right_badge:
        st.markdown("**🎯 Missing Target Skills (Priority Gaps)**")
        if missing_list:
            st.markdown(
                "".join(f'<span class="pill pill-gap">{s}</span>' for s in missing_list),
                unsafe_allow_html=True,
            )
        else:
            st.success("All target skills are already covered!")

    g_col1, g_col2 = st.columns([2, 1])
    with g_col1:
        gap_k = st.slider("Skill-gap recommendations (k)", min_value=1, max_value=8, value=4, key="k_gap")
    with g_col2:
        show_json_gap = st.toggle("Show Raw JSON", value=False, key="json_gap")

    if st.button("Compute Skill-Gap Courses", type="primary", key="btn_gap_rec"):
        try:
            resp = requests.post(
                f"{reco_endpoint.rstrip('/')}/recommend/skillgap",
                json={
                    "user_skills": user_skills,
                    "target_skills": target_skills,
                    "k": gap_k,
                },
                timeout=10,
            )
            resp.raise_for_status()
            data = resp.json()
            gap_items = data.get("items", [])

            st.success(f"Recommended **{len(gap_items)}** courses targeting missing skills: `{', '.join(data.get('missing_skills', []))}`")
            gap_cols = st.columns(2)
            for idx, cid in enumerate(gap_items):
                course_meta = CATALOG_COURSES.get(cid, {})
                matched_skills = [
                    sk for sk in course_meta.get("skills", [])
                    if sk.lower() in set(x.lower() for x in data.get("missing_skills", []))
                ]
                with gap_cols[idx % 2]:
                    render_course_card(
                        cid,
                        rank=idx + 1,
                        reason=f"Closes skill gaps: {', '.join(matched_skills) if matched_skills else 'General upskilling'}",
                    )

            if show_json_gap:
                st.json(data)
        except Exception as exc:
            st.error(f"Could not compute skill-gap recommendations: {exc}")

# TAB 4: Courses Catalog & Live Event Simulator
with tab_catalog:
    st.markdown("### Course Catalog & Student Event Simulator")
    st.caption("Filter courses by level or skill, and log simulated interactions (`VIEW`, `ENROLL`, `FINISH_LESSON`, `QUIZ_PASS`) for any student ID.")

    f_col1, f_col2 = st.columns(2)
    with f_col1:
        level_filter = st.selectbox("Filter by Level", options=["ALL", "BEGINNER", "INTERMEDIATE", "ADVANCED"])
    with f_col2:
        skill_filter = st.selectbox("Filter by Skill", options=["ALL"] + ALL_SKILLS)

    filtered_courses = [
        c for c in CATALOG_COURSES.values()
        if (level_filter == "ALL" or c["level"] == level_filter)
        and (skill_filter == "ALL" or skill_filter in c["skills"])
    ]

    cat_cols = st.columns(2)
    for idx, c in enumerate(filtered_courses):
        with cat_cols[idx % 2]:
            render_course_card(c["id"])

    st.divider()
    st.markdown("#### Simulate Student Interaction Event")
    s_col1, s_col2, s_col3, s_col4 = st.columns([2, 2, 2, 1.5])
    with s_col1:
        sim_user = st.text_input("Student ID for Event", value=user_id, key="sim_uid")
    with s_col2:
        sim_course = st.selectbox("Course ID", options=list(CATALOG_COURSES.keys()), key="sim_cid")
    with s_col3:
        sim_event = st.selectbox(
            "Event Type",
            options=["VIEW", "WISHLIST", "ENROLL", "START_LESSON", "FINISH_LESSON", "QUIZ_PASS", "RATE"],
            key="sim_ev",
        )
    with s_col4:
        st.write("")
        st.write("")
        if st.button("Log Event", use_container_width=True):
            st.session_state.sim_events.append(
                {"userId": sim_user, "courseId": sim_course, "event": sim_event}
            )
            ok, msg = sync_to_reco(reco_endpoint)
            if ok:
                st.success(f"Logged `{sim_event}` for `{sim_user}` on `{sim_course}` and synced FastAPI.")
            else:
                st.info(f"Logged locally ({len(st.session_state.sim_events)} events). Start FastAPI to sync.")

    st.dataframe(st.session_state.sim_events, use_container_width=True, hide_index=True)