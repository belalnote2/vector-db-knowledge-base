import streamlit as st
import json
import re
from pathlib import Path

# ─────────────────────────────────────────────
# Configuration
# ─────────────────────────────────────────────
BASE_DIR = Path(__file__).parent

st.set_page_config(
    page_title="Datacore AI Knowledge Base",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

NOTEBOOKS = [
    {
        "id": "01",
        "file": "01_Vector_DB_Foundations_and_Embeddings.ipynb",
        "title": "Vector DB Foundations",
        "status": "complete",
        "group": "Foundations",
        "emoji": "🔤",
        "description": "Why vector DBs exist, embeddings, chunking strategies, model selection",
    },
    {
        "id": "02",
        "file": "02_Distance_Metrics_Deep_Dive.ipynb",
        "title": "Distance Metrics",
        "status": "complete",
        "group": "Foundations",
        "emoji": "📐",
        "description": "Cosine, Euclidean, dot product, Manhattan, Hamming, Jaccard — formulas and use cases",
    },
    {
        "id": "03",
        "file": "03_Indexing_Algorithms_ANN.ipynb",
        "title": "Indexing Algorithms (ANN)",
        "status": "complete",
        "group": "Foundations",
        "emoji": "🌲",
        "description": "HNSW, IVF, PQ, ScaNN, DiskANN, filtered search strategies",
    },
    {
        "id": "04",
        "file": "04_Vector_DB_Comparison_and_Use_Cases.ipynb",
        "title": "Vector DB Comparison",
        "status": "complete",
        "group": "Retrieval & Systems",
        "emoji": "⚖️",
        "description": "Pinecone, Qdrant, Weaviate, Milvus, pgvector, MongoDB Atlas — side by side",
    },
    {
        "id": "05",
        "file": "05_ML_Concepts_and_Practical_Patterns.ipynb",
        "title": "ML Concepts & Patterns",
        "status": "complete",
        "group": "Retrieval & Systems",
        "emoji": "🤖",
        "description": "Contrastive learning, two-tower models, quantization, dimensionality reduction",
    },
    {
        "id": "06",
        "file": "06_Advanced_RAG_Patterns.ipynb",
        "title": "Advanced RAG Patterns",
        "status": "complete",
        "group": "Retrieval & Systems",
        "emoji": "🔗",
        "description": "HyDE, multi-query, re-ranking, Self-RAG, CRAG, GraphRAG, Agentic RAG",
    },
    {
        "id": "07",
        "file": "07_Hybrid_Search_and_Advanced_Retrieval.ipynb",
        "title": "Hybrid Search",
        "status": "complete",
        "group": "Retrieval & Systems",
        "emoji": "🔀",
        "description": "BM25, SPLADE, RRF, dense+sparse combination, implementation guides",
    },
    {
        "id": "08",
        "file": "08_Production_Engineering_and_MLOps.ipynb",
        "title": "Production & MLOps",
        "status": "todo",
        "group": "Production & Consulting",
        "emoji": "🏗️",
        "description": "Data pipelines, infrastructure sizing, monitoring, security, cost optimization",
    },
    {
        "id": "09",
        "file": "09_Datacore_AI_Consulting_Playbook.ipynb",
        "title": "Consulting Playbook",
        "status": "complete",
        "group": "Production & Consulting",
        "emoji": "💼",
        "description": "Client assessment, industry playbooks, ROI calculation, migration strategy",
    },
    {
        "id": "10",
        "file": "10_Evaluation_and_Quality_Assurance.ipynb",
        "title": "Evaluation & QA",
        "status": "todo",
        "group": "Production & Consulting",
        "emoji": "🎯",
        "description": "RAGAS, BEIR, MTEB, golden datasets, CI/CD evaluation, production monitoring",
    },
]

GROUPS = ["Foundations", "Retrieval & Systems", "Production & Consulting"]


# ─────────────────────────────────────────────
# CSS
# ─────────────────────────────────────────────
def inject_css():
    st.markdown(
        """
        <style>
        /* ── Layout ── */
        .main .block-container {
            max-width: 900px;
            padding-top: 2rem;
        }

        /* ── Hero header ── */
        .hero-header {
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
            border-radius: 12px;
            padding: 2rem 2.5rem;
            margin-bottom: 2rem;
            border-left: 4px solid #4f8ef7;
        }
        .hero-header h1 {
            color: #ffffff;
            font-size: 2rem;
            margin: 0 0 0.4rem 0;
            font-weight: 700;
        }
        .hero-header p {
            color: #a0aec0;
            margin: 0;
            font-size: 1rem;
        }

        /* ── Status badges ── */
        .badge-complete {
            display: inline-block;
            background: #1a4731;
            color: #48bb78;
            border: 1px solid #2f855a;
            border-radius: 20px;
            padding: 2px 10px;
            font-size: 0.72rem;
            font-weight: 600;
            letter-spacing: 0.03em;
        }
        .badge-todo {
            display: inline-block;
            background: #2d2d2d;
            color: #888;
            border: 1px solid #444;
            border-radius: 20px;
            padding: 2px 10px;
            font-size: 0.72rem;
            font-weight: 600;
            letter-spacing: 0.03em;
        }

        /* ── Notebook cards on Dashboard ── */
        .nb-card {
            background: #1e1e2e;
            border: 1px solid #2a2a3e;
            border-radius: 10px;
            padding: 1.1rem 1.3rem;
            margin-bottom: 0.75rem;
            transition: border-color 0.2s;
        }
        .nb-card:hover {
            border-color: #4f8ef7;
        }
        .nb-card-complete {
            border-left: 3px solid #48bb78;
        }
        .nb-card-todo {
            border-left: 3px solid #555;
        }
        .nb-card h4 {
            margin: 0 0 0.25rem 0;
            font-size: 1rem;
            color: #e2e8f0;
        }
        .nb-card p {
            margin: 0;
            color: #718096;
            font-size: 0.85rem;
        }

        /* ── Metric cards ── */
        .metric-row {
            display: flex;
            gap: 1rem;
            margin-bottom: 1.5rem;
        }
        .metric-card {
            flex: 1;
            background: #1e1e2e;
            border: 1px solid #2a2a3e;
            border-radius: 10px;
            padding: 1.2rem 1.5rem;
            text-align: center;
        }
        .metric-card .metric-value {
            font-size: 2.2rem;
            font-weight: 700;
            color: #4f8ef7;
        }
        .metric-card .metric-label {
            color: #718096;
            font-size: 0.85rem;
            margin-top: 0.2rem;
        }

        /* ── Code blocks ── */
        .stCode > div {
            background: #1e1e1e !important;
            border: 1px solid #3a3a3a !important;
            border-radius: 8px !important;
        }

        /* ── Search result cards ── */
        .search-result {
            background: #1e1e2e;
            border: 1px solid #2a2a3e;
            border-radius: 8px;
            padding: 1rem 1.2rem;
            margin-bottom: 0.6rem;
        }
        .search-result .nb-name {
            font-size: 0.78rem;
            color: #4f8ef7;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            margin-bottom: 0.4rem;
        }
        .search-result pre {
            background: #111;
            border-radius: 6px;
            padding: 0.6rem 0.8rem;
            font-size: 0.82rem;
            color: #cdd6f4;
            margin: 0;
            white-space: pre-wrap;
            word-break: break-word;
        }

        /* ── TOC ── */
        .toc-box {
            background: #161625;
            border: 1px solid #2a2a3e;
            border-radius: 10px;
            padding: 1.2rem 1.5rem;
            margin-bottom: 2rem;
        }
        .toc-box h3 {
            margin: 0 0 0.8rem 0;
            color: #a0aec0;
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
        }
        .toc-box ul {
            margin: 0;
            padding-left: 1.2rem;
        }
        .toc-box li {
            color: #718096;
            font-size: 0.9rem;
            line-height: 1.7;
        }
        .toc-box li.toc-h3 {
            padding-left: 1rem;
            font-size: 0.84rem;
        }

        /* ── Group header in sidebar ── */
        .sidebar-group {
            font-size: 0.7rem;
            font-weight: 700;
            letter-spacing: 0.1em;
            text-transform: uppercase;
            color: #4a5568;
            padding: 0.8rem 0 0.3rem 0.3rem;
        }

        /* ── Section divider ── */
        hr { border-color: #2a2a3e; }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ─────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────
@st.cache_data
def load_notebook(filepath: str):
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def get_source(cell) -> str:
    src = cell.get("source", "")
    return "".join(src) if isinstance(src, list) else src


def notebook_filepath(nb: dict) -> Path:
    return BASE_DIR / nb["file"]


def notebook_exists(nb: dict) -> bool:
    return notebook_filepath(nb).exists()


def status_badge(status: str) -> str:
    if status == "complete":
        return '<span class="badge-complete">✅ Complete</span>'
    return '<span class="badge-todo">🔲 Coming Soon</span>'


def sidebar_icon(status: str) -> str:
    return "✅" if status == "complete" else "🔲"


def extract_toc(cells) -> list[dict]:
    """Extract h2/h3 headings from markdown cells for table of contents."""
    toc = []
    for cell in cells:
        if cell.get("cell_type") != "markdown":
            continue
        src = get_source(cell)
        for line in src.splitlines():
            m2 = re.match(r"^## (.+)", line)
            m3 = re.match(r"^### (.+)", line)
            if m2:
                toc.append({"level": 2, "text": m2.group(1).strip()})
            elif m3:
                toc.append({"level": 3, "text": m3.group(1).strip()})
    return toc


def code_cell_title(source: str) -> str:
    """Extract first comment line as a title for the code expander."""
    for line in source.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            title = stripped.lstrip("#").strip()
            if title:
                return title[:80]
    return "Code Example"


def render_notebook_cells(cells):
    """Render all cells of a notebook."""
    for cell in cells:
        cell_type = cell.get("cell_type", "")
        source = get_source(cell)
        if not source.strip():
            continue

        if cell_type == "markdown":
            st.markdown(source)

        elif cell_type == "code":
            title = code_cell_title(source)
            with st.expander(f"▶  {title}", expanded=True):
                st.code(source, language="python")


@st.cache_data
def search_all_notebooks(query: str) -> list[dict]:
    """Search all notebooks for cells containing query (case-insensitive)."""
    results = []
    q = query.lower()
    for nb in NOTEBOOKS:
        fp = notebook_filepath(nb)
        if not fp.exists():
            continue
        try:
            data = load_notebook(str(fp))
        except Exception:
            continue
        for cell in data.get("cells", []):
            src = get_source(cell)
            if q in src.lower():
                excerpt = src[:400].strip()
                results.append(
                    {
                        "nb_id": nb["id"],
                        "nb_title": nb["title"],
                        "nb_emoji": nb["emoji"],
                        "cell_type": cell.get("cell_type", ""),
                        "excerpt": excerpt,
                    }
                )
    return results


def complete_count() -> int:
    return sum(1 for nb in NOTEBOOKS if nb["status"] == "complete")


# ─────────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────────
def render_sidebar():
    with st.sidebar:
        st.markdown("## 🧠 Datacore AI")
        st.markdown("**Knowledge Base**")
        st.markdown("---")

        # Search box — triggers search page
        search_val = st.text_input(
            "🔍 Search",
            value=st.session_state.get("search_query", ""),
            placeholder="e.g. HNSW, RRF, RAGAS…",
            key="sidebar_search",
            label_visibility="collapsed",
        )
        if search_val != st.session_state.get("search_query", ""):
            st.session_state.search_query = search_val
            st.session_state.current_page = "search"
            st.rerun()

        st.markdown("---")

        # Core pages
        if st.button("🏠  Knowledge Map", use_container_width=True):
            st.session_state.current_page = "home"
            st.rerun()

        if st.button("📊  Progress Dashboard", use_container_width=True):
            st.session_state.current_page = "dashboard"
            st.rerun()

        st.markdown("---")

        # Notebook groups
        current_group = None
        for nb in NOTEBOOKS:
            if nb["group"] != current_group:
                current_group = nb["group"]
                st.markdown(
                    f'<div class="sidebar-group">{current_group}</div>',
                    unsafe_allow_html=True,
                )

            icon = sidebar_icon(nb["status"])
            label = f"{icon} {nb['id']}  {nb['title']}"
            disabled = nb["status"] == "todo" and not notebook_exists(nb)

            if st.button(
                label,
                key=f"nb_btn_{nb['id']}",
                use_container_width=True,
                disabled=disabled,
            ):
                st.session_state.current_page = f"notebook_{nb['id']}"
                st.rerun()

        st.markdown("---")
        done = complete_count()
        total = len(NOTEBOOKS)
        pct = int(done / total * 100)
        st.markdown(
            f"<small style='color:#718096'>Progress: {done}/{total} notebooks ({pct}%)</small>",
            unsafe_allow_html=True,
        )
        st.progress(done / total)


# ─────────────────────────────────────────────
# Pages
# ─────────────────────────────────────────────
def page_home():
    done = complete_count()
    total = len(NOTEBOOKS)

    st.markdown(
        f"""
        <div class="hero-header">
            <h1>🧠 Datacore AI Knowledge Base</h1>
            <p>Vector database engineering · RAG patterns · Consulting playbook</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Notebooks", total)
    with col2:
        st.metric("Complete", done)
    with col3:
        st.metric("In Progress", total - done)

    st.progress(done / total, text=f"{done} of {total} notebooks complete ({int(done/total*100)}%)")

    st.markdown("---")

    # Render KNOWLEDGE_MAP.md
    map_path = BASE_DIR / "KNOWLEDGE_MAP.md"
    if map_path.exists():
        content = map_path.read_text(encoding="utf-8")
        st.markdown(content)
    else:
        st.warning("KNOWLEDGE_MAP.md not found in knowledge directory.")


def page_dashboard():
    done = complete_count()
    total = len(NOTEBOOKS)

    st.markdown(
        """
        <div class="hero-header">
            <h1>📊 Progress Dashboard</h1>
            <p>Track your knowledge base completion</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Metric row
    st.markdown(
        f"""
        <div class="metric-row">
            <div class="metric-card">
                <div class="metric-value">{total}</div>
                <div class="metric-label">Total Notebooks</div>
            </div>
            <div class="metric-card">
                <div class="metric-value" style="color:#48bb78">{done}</div>
                <div class="metric-label">Complete</div>
            </div>
            <div class="metric-card">
                <div class="metric-value" style="color:#ed8936">{total - done}</div>
                <div class="metric-label">Coming Soon</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    pct = int(done / total * 100)
    st.progress(done / total, text=f"{pct}% complete — {done} of {total} notebooks ready")

    st.markdown("---")

    # Notebook cards by group
    current_group = None
    for nb in NOTEBOOKS:
        if nb["group"] != current_group:
            current_group = nb["group"]
            st.markdown(f"### {current_group}")

        card_class = "nb-card-complete" if nb["status"] == "complete" else "nb-card-todo"
        badge = status_badge(nb["status"])

        col_card, col_btn = st.columns([5, 1])
        with col_card:
            st.markdown(
                f"""
                <div class="nb-card {card_class}">
                    <h4>{nb['emoji']}  {nb['id']}. {nb['title']} &nbsp; {badge}</h4>
                    <p>{nb['description']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with col_btn:
            st.markdown("<br>", unsafe_allow_html=True)
            if nb["status"] == "complete" or notebook_exists(nb):
                if st.button("Open →", key=f"dash_btn_{nb['id']}"):
                    st.session_state.current_page = f"notebook_{nb['id']}"
                    st.rerun()
            else:
                st.markdown(
                    '<span style="color:#555; font-size:0.85rem">Soon</span>',
                    unsafe_allow_html=True,
                )


def page_notebook(nb_id: str):
    nb_info = next((n for n in NOTEBOOKS if n["id"] == nb_id), None)
    if nb_info is None:
        st.error(f"Notebook {nb_id} not found in registry.")
        return

    fp = notebook_filepath(nb_info)

    # ── Coming Soon ──────────────────────────────────
    if not fp.exists():
        st.markdown(
            f"""
            <div class="hero-header">
                <h1>{nb_info['emoji']}  {nb_info['id']}. {nb_info['title']}</h1>
                <p>{nb_info['description']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.info(
            f"📝 **This notebook is coming soon.**\n\n"
            f"*{nb_info['title']}* hasn't been created yet. "
            f"Check the Knowledge Map for planned content.",
            icon="🔲",
        )
        _nav_buttons(nb_id)
        return

    # ── Load notebook ─────────────────────────────────
    try:
        data = load_notebook(str(fp))
    except Exception as e:
        st.error(f"Failed to load notebook: {e}")
        return

    cells = data.get("cells", [])

    # ── Header ────────────────────────────────────────
    st.markdown(
        f"""
        <div class="hero-header">
            <h1>{nb_info['emoji']}  {nb_info['id']}. {nb_info['title']}</h1>
            <p>{nb_info['description']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Table of Contents ─────────────────────────────
    toc = extract_toc(cells)
    if toc:
        toc_items = ""
        for item in toc:
            css_class = "toc-h3" if item["level"] == 3 else ""
            prefix = "└ " if item["level"] == 3 else ""
            toc_items += f'<li class="{css_class}">{prefix}{item["text"]}</li>\n'
        st.markdown(
            f"""
            <div class="toc-box">
                <h3>📋 Table of Contents</h3>
                <ul>{toc_items}</ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("---")

    # ── Render cells ──────────────────────────────────
    render_notebook_cells(cells)

    st.markdown("---")
    _nav_buttons(nb_id)


def _nav_buttons(current_id: str):
    """Prev / Next navigation buttons below a notebook."""
    ids = [nb["id"] for nb in NOTEBOOKS]
    try:
        idx = ids.index(current_id)
    except ValueError:
        return

    col_prev, col_mid, col_next = st.columns([1, 3, 1])

    with col_prev:
        if idx > 0:
            prev = NOTEBOOKS[idx - 1]
            if st.button(f"← {prev['id']} {prev['title']}", use_container_width=True):
                st.session_state.current_page = f"notebook_{prev['id']}"
                st.rerun()

    with col_mid:
        if st.button("📊 Back to Dashboard", use_container_width=True):
            st.session_state.current_page = "dashboard"
            st.rerun()

    with col_next:
        if idx < len(NOTEBOOKS) - 1:
            nxt = NOTEBOOKS[idx + 1]
            if st.button(f"{nxt['id']} {nxt['title']} →", use_container_width=True):
                st.session_state.current_page = f"notebook_{nxt['id']}"
                st.rerun()


def page_search():
    st.markdown(
        """
        <div class="hero-header">
            <h1>🔍 Search Knowledge Base</h1>
            <p>Search across all notebooks — markdown and code cells</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    query = st.text_input(
        "Search query",
        value=st.session_state.get("search_query", ""),
        placeholder="e.g. HNSW, RRF, cosine similarity, contextual retrieval…",
        key="search_main_input",
    )

    if query != st.session_state.get("search_query", ""):
        st.session_state.search_query = query

    if not query.strip():
        st.markdown(
            "<p style='color:#718096; margin-top:1rem'>Enter a search term above to find matching notebook cells.</p>",
            unsafe_allow_html=True,
        )
        return

    with st.spinner("Searching…"):
        results = search_all_notebooks(query.strip())

    if not results:
        st.warning(f"No results found for **{query}**. Try a different keyword.")
        return

    st.success(f"Found **{len(results)} matching cell(s)** for '{query}'")
    st.markdown("---")

    # Group by notebook
    grouped: dict[str, list] = {}
    for r in results:
        key = f"{r['nb_id']} — {r['nb_title']}"
        grouped.setdefault(key, []).append(r)

    for group_label, group_results in grouped.items():
        nb_id = group_results[0]["nb_id"]
        nb_emoji = group_results[0]["nb_emoji"]
        nb_title = group_results[0]["nb_title"]

        st.markdown(f"#### {nb_emoji} {group_label} &nbsp; ({len(group_results)} match{'es' if len(group_results) != 1 else ''})")

        for r in group_results:
            # Highlight query in excerpt
            excerpt = r["excerpt"]
            cell_label = "📝 Markdown" if r["cell_type"] == "markdown" else "💻 Code"
            st.markdown(
                f"""
                <div class="search-result">
                    <div class="nb-name">{cell_label}</div>
                    <pre>{excerpt}</pre>
                </div>
                """,
                unsafe_allow_html=True,
            )

        col_jump, _ = st.columns([1, 3])
        with col_jump:
            if st.button(f"Open {nb_title} →", key=f"search_jump_{nb_id}"):
                st.session_state.current_page = f"notebook_{nb_id}"
                st.rerun()

        st.markdown("---")


# ─────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────
def main():
    inject_css()

    # Initialise session state
    if "current_page" not in st.session_state:
        st.session_state.current_page = "home"
    if "search_query" not in st.session_state:
        st.session_state.search_query = ""

    render_sidebar()

    page = st.session_state.current_page

    if page == "home":
        page_home()
    elif page == "dashboard":
        page_dashboard()
    elif page == "search":
        page_search()
    elif page.startswith("notebook_"):
        nb_id = page.replace("notebook_", "")
        page_notebook(nb_id)
    else:
        page_home()


if __name__ == "__main__":
    main()
