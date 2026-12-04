import base64
import html
import io
import random
from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Quiz Platform", page_icon="🩺", layout="centered")

REQUIRED_COLUMNS = [
    "Pytanie",
    "ODP A",
    "ODP B",
    "ODP C",
    "ODP D",
    "ODP E",
    "ODPOWIEDŹ PRAWIDŁOWA",
    "WSKAZÓWKA",
    "WYJAŚNIENIE",
]

OPTION_LETTERS = ["A", "B", "C", "D", "E"]

PREDEFINED_CATEGORIES = {
    "quiz_urazy_czaszkowo_mozgowe_i_kregoslupa": "Urazy czaszkowo-mózgowe i kręgosłupa",
    "quiz_amputacje_urazowe_podstawy": "Amputacje urazowe – podstawy",
    "quiz_choroby_tarczycy_leczone_chirurgicznie": "Choroby tarczycy leczone chirurgicznie",
    "quiz_oparzenia_i_odmrozenia": "Oparzenia i odmrożenia",
    "quiz_rany_rodzaje_podzial_ocena_i_leczenie": "Rany – rodzaje, podział, ocena i leczenie",
    "quiz_urazy_jamy_brzusznej": "Urazy jamy brzusznej",
    "quiz_urazy_narzadu_ruchu": "Urazy narządu ruchu",
    "quiz_wspolczesna_diagnostyka_i_leczenie_w_chirurgii": "Współczesna diagnostyka i leczenie w chirurgii",
    "quiz_choroby_ukladu_oddechowego_chirurgia": "Choroby układu oddechowego – chirurgia",
    "quiz_choroby_ukladu_krazenia_chirurgia": "Choroby układu krążenia – chirurgia",
}

ALL_TOPICS_KEY = "__ALL_TOPICS__"
BASE_DIR = Path(__file__).resolve().parent
SEARCH_DIRS = [BASE_DIR, BASE_DIR / "pytania", BASE_DIR / "data", BASE_DIR / "quizy"]

TEMPLATE_SAMPLE = [
    {
        "Pytanie": "Przykładowe pytanie testowe — zastąp własną treścią.",
        "ODP A": "Wariant A",
        "ODP B": "Wariant B",
        "ODP C": "Wariant C",
        "ODP D": "Wariant D",
        "ODP E": "",
        "ODPOWIEDŹ PRAWIDŁOWA": "A",
        "WSKAZÓWKA": "Krótka podpowiedź bez odwołań do liter.",
        "WYJAŚNIENIE": "Wyjaśnienie, dlaczego poprawna odpowiedź jest właściwa, a pozostałe są błędne.",
    }
]


def inject_modern_css():
  streak_html = (
    f'<span class="pill pill-streak">🔥 Seria: {streak}</span>' if streak > 0 else ""
)
meta_html = (
    f'<div class="top-meta-bar">'
    f'<span class="pill">🩺 {html.escape(active_badge)}</span>'
    f'<div style="display:flex; gap:8px; align-items:center;">'
    f'{streak_html}'
    f'<span class="pill pill-score">✅ {correct_count}/{answered_count}</span>'
    f'</div>'
    f'</div>'
)
st.markdown(meta_html, unsafe_allow_html=True)
        }

        /* Pasek statusu i pigułki (badges) */
        .top-meta-bar {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 8px;
            margin-bottom: 8px;
        }
        .pill {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 4px 12px;
            border-radius: 999px;
            font-size: 0.82rem;
            font-weight: 600;
            background: rgba(20, 184, 166, 0.14);
            color: #5EEAD4;
            border: 1px solid rgba(20, 184, 166, 0.35);
        }
        .pill-streak {
            background: rgba(245, 158, 11, 0.14);
            color: #FCD34D;
            border: 1px solid rgba(245, 158, 11, 0.35);
        }
        .pill-score {
            background: rgba(148, 163, 184, 0.14);
            color: #E2E8F0;
            border: 1px solid rgba(148, 163, 184, 0.28);
        }

        /* Karta pytania */
        .question-card {
            background: #1E293B;
            border: 1px solid rgba(148, 163, 184, 0.22);
            border-radius: 16px;
            padding: 20px 22px;
            margin-bottom: 16px;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.22);
        }
        .question-number {
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: #94A3B8;
            font-weight: 700;
            margin-bottom: 6px;
        }
        .question-text {
            font-size: 1.18rem;
            line-height: 1.5;
            font-weight: 600;
            color: #F8FAFC;
            margin: 0;
        }

        /* Zamiana st.radio na klikalne karty */
        div[role="radiogroup"] {
            gap: 10px;
        }
        div[role="radiogroup"] > label {
            background: #1E293B;
            border: 1.5px solid rgba(148, 163, 184, 0.24);
            border-radius: 12px;
            padding: 13px 16px !important;
            margin: 0 !important;
            width: 100%;
            transition: all 0.18s ease;
            cursor: pointer;
        }
        div[role="radiogroup"] > label:hover {
            border-color: #14B8A6;
            background: rgba(20, 184, 166, 0.08);
            transform: translateY(-1px);
        }
        div[role="radiogroup"] > label:has(input:checked) {
            border-color: #14B8A6;
            background: rgba(20, 184, 166, 0.16);
            box-shadow: 0 0 0 1px #14B8A6;
        }
        div[role="radiogroup"] > label p {
            font-size: 1rem !important;
            line-height: 1.4 !important;
        }

        /* Karty odpowiedzi po sprawdzeniu */
        .answer-card {
            border-radius: 12px;
            padding: 13px 16px;
            margin-bottom: 10px;
            font-size: 1rem;
            line-height: 1.4;
            border: 1.5px solid rgba(148, 163, 184, 0.2);
            background: #1E293B;
            color: #CBD5E1;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
        }
        .answer-card.correct {
            border-color: #10B981;
            background: rgba(16, 185, 129, 0.16);
            color: #ECFDF5;
            font-weight: 600;
        }
        .answer-card.wrong {
            border-color: #EF4444;
            background: rgba(239, 68, 68, 0.16);
            color: #FEF2F2;
            font-weight: 600;
        }
        .answer-badge {
            font-size: 0.78rem;
            font-weight: 700;
            white-space: nowrap;
            opacity: 0.95;
        }

        /* Zaokrąglone przyciski */
        .stButton > button {
            border-radius: 10px;
            font-weight: 600;
            min-height: 44px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def clean_cell(value) -> str:
    if pd.isna(value):
        return ""
    text = str(value).strip()
    return "" if text.lower() == "nan" else text


def format_auto_label(stem: str) -> str:
    name = stem
    if name.lower().startswith("quiz_"):
        name = name[5:]
    return name.replace("_", " ").strip().capitalize()


def find_excel_path(stem: str):
    for directory in SEARCH_DIRS:
        candidate = directory / f"{stem}.xlsx"
        if candidate.is_file():
            return candidate
    return None


@st.cache_data(show_spinner=False)
def load_gif_base64(filename: str):
    """Szuka pliku GIF w repozytorium i koduje go do Base64."""
    gif_dirs = [BASE_DIR, BASE_DIR / "assets", BASE_DIR / "images", BASE_DIR / "static"]
    for directory in gif_dirs:
        gif_path = directory / filename
        if gif_path.is_file():
            return base64.b64encode(gif_path.read_bytes()).decode("utf-8")
    return None


def render_flying_axe(filename: str = "axe.gif", height_px: int = 44, duration_s: float = 5.5):
    """Wyświetla animowany GIF przelatujący płynnie od lewej do prawej i z powrotem."""
    gif_b64 = load_gif_base64(filename)
    if not gif_b64:
        return

    st.markdown(
        f"""
        <style>
        .axe-track {{
            position: relative;
            width: 100%;
            height: {height_px + 6}px;
            overflow: hidden;
            margin-top: 2px;
            margin-bottom: -14px;
        }}
        .axe-sprite {{
            position: absolute;
            top: 3px;
            height: {height_px}px;
            width: auto;
            animation: fly-axe {duration_s}s linear infinite;
            pointer-events: none;
        }}
        @keyframes fly-axe {{
            0%   {{ left: 0%;   transform: translateX(0%); }}
            50%  {{ left: 100%; transform: translateX(-100%); }}
            100% {{ left: 0%;   transform: translateX(0%); }}
        }}
        </style>
        <div class="axe-track">
            <img class="axe-sprite" src="data:image/gif;base64,{gif_b64}" alt="Latająca siekiera" />
        </div>
        """,
        unsafe_allow_html=True,
    )


def discover_catalog():
    catalog = {}

    for stem, label in PREDEFINED_CATEGORIES.items():
        catalog[stem] = {
            "label": label,
            "path": find_excel_path(stem),
        }

    ignored_stems = {"szablon_quizu"}
    for directory in SEARCH_DIRS:
        if not directory.is_dir():
            continue
        for file_path in sorted(directory.glob("*.xlsx")):
            stem = file_path.stem
            if stem.startswith("~$") or stem in catalog or stem.lower() in ignored_stems:
                continue
            catalog[stem] = {
                "label": format_auto_label(stem),
                "path": file_path,
            }

    return catalog


@st.cache_data(show_spinner=False)
def read_excel_cached(path_str: str, mtime: float) -> pd.DataFrame:
    return pd.read_excel(path_str, dtype=str)


def parse_dataframe(df: pd.DataFrame, category_label: str = "", start_id: int = 0):
    df = df.copy()
    df.columns = [str(col).strip() for col in df.columns]

    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        prefix = f"[{category_label}] " if category_label else ""
        return None, [f"{prefix}Brakujące wymagane kolumny: {', '.join(missing)}"]

    questions = []
    warnings = []
    prefix = f"[{category_label}] " if category_label else ""

    for idx, row in df.iterrows():
        q_text = clean_cell(row["Pytanie"])
        if not q_text:
            continue

        options = []
        valid_letters = {}
        for letter in OPTION_LETTERS:
            opt_text = clean_cell(row[f"ODP {letter}"])
            if opt_text:
                options.append((letter, opt_text))
                valid_letters[letter] = opt_text

        raw_correct = clean_cell(row["ODPOWIEDŹ PRAWIDŁOWA"]).upper()
        normalized_correct = raw_correct.replace("ODP", "").strip(" .):")

        if len(options) < 2:
            warnings.append(
                f"{prefix}Wiersz {idx + 2}: pominięto (mniej niż 2 niepuste odpowiedzi)."
            )
            continue

        if normalized_correct not in valid_letters:
            warnings.append(
                f"{prefix}Wiersz {idx + 2}: pominięto (nieprawidłowy klucz odpowiedzi '{raw_correct}' lub pusta kolumna ODP {normalized_correct})."
            )
            continue

        questions.append(
            {
                "id": start_id + len(questions),
                "category": category_label,
                "question": q_text,
                "options": options,
                "correct_letter": normalized_correct,
                "correct_text": valid_letters[normalized_correct],
                "hint": clean_cell(row["WSKAZÓWKA"]),
                "explanation": clean_cell(row["WYJAŚNIENIE"]),
            }
        )

    if not questions:
        return None, warnings or [f"{prefix}Plik nie zawiera żadnych poprawnych pytań."]

    return questions, warnings


def build_template_excel() -> bytes:
    df_template = pd.DataFrame(TEMPLATE_SAMPLE, columns=REQUIRED_COLUMNS)
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df_template.to_excel(writer, index=False, sheet_name="Pytania")
    return buffer.getvalue()


def clear_radio_keys():
    for key in list(st.session_state.keys()):
        if key.startswith("radio_active_"):
            del st.session_state[key]


def generate_option_orders(questions, shuffle_answers: bool) -> dict:
    orders = {}
    for q in questions:
        opts = list(q["options"])
        if shuffle_answers:
            random.shuffle(opts)
        orders[q["id"]] = opts
    return orders


def generate_question_order(questions, shuffle_questions: bool) -> list:
    order = [q["id"] for q in questions]
    if shuffle_questions:
        random.shuffle(order)
    return order


def init_quiz_session(questions, source_id: str, source_label: str):
    shuffle_q = st.session_state.get("shuffle_questions", False)
    shuffle_a = st.session_state.get("shuffle_answers", False)

    clear_radio_keys()
    st.session_state.session_nonce = st.session_state.get("session_nonce", 0) + 1
    st.session_state.source_id = source_id
    st.session_state.source_label = source_label
    st.session_state.questions = questions
    st.session_state.questions_map = {q["id"]: q for q in questions}
    st.session_state.question_order = generate_question_order(questions, shuffle_q)
    st.session_state.option_orders = generate_option_orders(questions, shuffle_a)
    st.session_state.answers = {}
    st.session_state.current_idx = 0
    st.session_state.only_wrong = False
    st.session_state.streak = 0
    st.session_state.best_streak = 0
    st.session_state.celebrated_completion = False


def on_shuffle_questions_change():
    if "questions" in st.session_state:
        st.session_state.question_order = generate_question_order(
            st.session_state.questions, st.session_state.shuffle_questions
        )
        st.session_state.current_idx = 0


def on_shuffle_answers_change():
    if "questions" in st.session_state:
        st.session_state.option_orders = generate_option_orders(
            st.session_state.questions, st.session_state.shuffle_answers
        )


def reset_quiz():
    if "questions" in st.session_state:
        clear_radio_keys()
        st.session_state.session_nonce = st.session_state.get("session_nonce", 0) + 1
        st.session_state.answers = {}
        st.session_state.current_idx = 0
        st.session_state.only_wrong = False
        st.session_state.streak = 0
        st.session_state.best_streak = 0
        st.session_state.celebrated_completion = False
        st.session_state.question_order = generate_question_order(
            st.session_state.questions, st.session_state.get("shuffle_questions", False)
        )
        st.session_state.option_orders = generate_option_orders(
            st.session_state.questions, st.session_state.get("shuffle_answers", False)
        )


def sync_from_slider():
    st.session_state.current_idx = st.session_state.nav_slider - 1


def go_prev():
    st.session_state.current_idx = max(0, st.session_state.current_idx - 1)


def go_next(max_idx: int):
    st.session_state.current_idx = min(max_idx, st.session_state.current_idx + 1)


def jump_to(idx: int):
    st.session_state.current_idx = idx


def check_answer(qid: int, chosen_letter: str, correct_letter: str):
    is_correct = chosen_letter == correct_letter
    st.session_state.answers[qid] = {
        "selected_letter": chosen_letter,
        "is_correct": is_correct,
    }

    if is_correct:
        st.session_state.streak = st.session_state.get("streak", 0) + 1
        st.session_state.best_streak = max(
            st.session_state.get("best_streak", 0), st.session_state.streak
        )
        if st.session_state.streak in {3, 5, 10, 15, 20}:
            st.session_state.pending_toast = (
                f"🔥 Seria {st.session_state.streak} poprawnych z rzędu!"
            )
    else:
        st.session_state.streak = 0


def retry_question(qid: int, radio_key: str):
    if qid in st.session_state.answers:
        del st.session_state.answers[qid]
    if radio_key in st.session_state:
        del st.session_state[radio_key]
    st.session_state.celebrated_completion = False


# --- STYLE CSS ---
inject_modern_css()

# --- POWIADOMIENIE TOAST (JEŚLI OČEKUJE) ---
if st.session_state.get("pending_toast"):
    st.toast(st.session_state.pending_toast)
    st.session_state.pending_toast = None

# --- WYKRYWANIE KATALOGU PLIKÓW W REPOZYTORIUM ---
catalog = discover_catalog()
available_stems = [stem for stem, info in catalog.items() if info["path"] is not None]

category_keys = list(catalog.keys())
if len(available_stems) >= 2:
    category_keys.append(ALL_TOPICS_KEY)

default_cat_idx = 0
if available_stems:
    default_cat_idx = category_keys.index(available_stems[0])


def format_category_option(key: str) -> str:
    if key == ALL_TOPICS_KEY:
        return f"📚 Wszystkie dostępne tematy ({len(available_stems)} baz)"
    info = catalog[key]
    if info["path"] is None:
        return f"⚠️ {info['label']} (brak pliku)"
    return info["label"]


# --- PASEK BOCZNY: WYBÓR KATEGORII + DODATKOWY EXCEL ---
with st.sidebar:
    st.header("📚 Tematyka quizu")

    uploaded_file = st.session_state.get("custom_excel_uploader")

    selected_category = st.selectbox(
        "Wybierz dział z bazy:",
        options=category_keys,
        index=default_cat_idx,
        format_func=format_category_option,
        disabled=(uploaded_file is not None),
        help=(
            "Usuń wgrany własny plik (X poniżej), aby wrócić do kategorii z bazy."
            if uploaded_file is not None
            else "Wybierz jeden z plików Excel zapisanych w repozytorium GitHub."
        ),
    )

    st.divider()
    st.subheader("📤 Dodatkowy plik Excel")

    uploaded_file = st.file_uploader(
        "Wgraj własny plik (.xlsx)",
        type=["xlsx"],
        key="custom_excel_uploader",
        help="Wymagane kolumny: Pytanie, ODP A–E, ODPOWIEDŹ PRAWIDŁOWA, WSKAZÓWKA, WYJAŚNIENIE",
    )

    st.download_button(
        label="⬇️ Pobierz szablon Excel",
        data=build_template_excel(),
        file_name="szablon_quizu.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True,
    )


# --- ŁADOWANIE DANYCH ---
if uploaded_file is not None:
    file_sig = f"upload::{uploaded_file.name}_{uploaded_file.size}"
    if st.session_state.get("source_id") != file_sig:
        try:
            raw_df = pd.read_excel(uploaded_file, dtype=str)
            parsed_q, parse_warnings = parse_dataframe(
                raw_df, category_label=uploaded_file.name
            )
            if parsed_q is None:
                for err in parse_warnings:
                    st.error(err)
                st.stop()
            init_quiz_session(parsed_q, file_sig, f"Własny plik: {uploaded_file.name}")
            st.session_state.last_warnings = parse_warnings
        except Exception as exc:
            st.error(f"Nie udało się odczytać pliku Excel: {exc}")
            st.stop()
    with st.sidebar:
        st.success(f"Aktywny: {uploaded_file.name}")

elif selected_category == ALL_TOPICS_KEY:
    mtimes = [
        f"{stem}:{catalog[stem]['path'].stat().st_mtime}" for stem in available_stems
    ]
    mix_sig = "repo_all::" + "|".join(mtimes)
    if st.session_state.get("source_id") != mix_sig:
        all_questions = []
        all_warnings = []
        for stem in available_stems:
            path = catalog[stem]["path"]
            label = catalog[stem]["label"]
            try:
                raw_df = read_excel_cached(str(path), path.stat().st_mtime)
                parsed_q, parse_warnings = parse_dataframe(
                    raw_df, category_label=label, start_id=len(all_questions)
                )
                if parsed_q:
                    all_questions.extend(parsed_q)
                all_warnings.extend(parse_warnings)
            except Exception as exc:
                all_warnings.append(f"[{label}] Błąd odczytu pliku: {exc}")

        if not all_questions:
            st.error("Nie udało się wczytać pytań z żadnego pliku w repozytorium.")
            for w in all_warnings:
                st.warning(w)
            st.stop()

        init_quiz_session(
            all_questions, mix_sig, f"Wszystkie dostępne tematy ({len(available_stems)})"
        )
        st.session_state.last_warnings = all_warnings

else:
    cat_info = catalog[selected_category]
    cat_path = cat_info["path"]
    cat_label = cat_info["label"]

    if cat_path is None:
        st.title("🩺 Quiz Platform")
        st.warning(
            f"Nie znaleziono pliku **`{selected_category}.xlsx`** w repozytorium.\n\n"
            "Dodaj ten plik do głównego katalogu repozytorium (obok `app.py`) albo do folderu `pytania/`, "
            "albo wgraj własny plik Excel na pasku bocznym."
        )
        st.stop()

    file_sig = f"repo::{selected_category}_{cat_path.stat().st_mtime}"
    if st.session_state.get("source_id") != file_sig:
        try:
            raw_df = read_excel_cached(str(cat_path), cat_path.stat().st_mtime)
            parsed_q, parse_warnings = parse_dataframe(raw_df, category_label=cat_label)
            if parsed_q is None:
                for err in parse_warnings:
                    st.error(err)
                st.stop()
            init_quiz_session(parsed_q, file_sig, cat_label)
            st.session_state.last_warnings = parse_warnings
        except Exception as exc:
            st.error(f"Nie udało się odczytać pliku {cat_path.name}: {exc}")
            st.stop()


# --- PASEK BOCZNY: USTAWIENIA I STATYSTYKI ---
total_all = len(st.session_state.questions)
answers = st.session_state.answers
answered_count = len(answers)
correct_count = sum(1 for a in answers.values() if a["is_correct"])
wrong_count = answered_count - correct_count
streak = st.session_state.get("streak", 0)
best_streak = st.session_state.get("best_streak", 0)

with st.sidebar:
    if st.session_state.get("last_warnings"):
        with st.expander("⚠️ Uwagi do wczytanego pliku"):
            for w in st.session_state.last_warnings:
                st.warning(w)

    st.divider()
    st.header("⚙️ Ustawienia nauki")

    st.checkbox(
        "Losuj kolejność pytań",
        key="shuffle_questions",
        on_change=on_shuffle_questions_change,
    )
    st.checkbox(
        "Losuj kolejność odpowiedzi",
        key="shuffle_answers",
        on_change=on_shuffle_answers_change,
    )
    only_wrong = st.checkbox(
        "Pokaż tylko błędnie rozwiązane",
        key="only_wrong",
    )

    st.divider()
    st.button(
        "🔄 Resetuj postęp quizu",
        on_click=reset_quiz,
        use_container_width=True,
    )

    st.divider()
    st.header("📊 Postęp")
    col_s1, col_s2 = st.columns(2)
    col_s1.metric("Rozwiązane", f"{answered_count}/{total_all}")
    col_s2.metric("Poprawne", f"{correct_count}")
    if best_streak > 0:
        st.caption(f"🔥 Najlepsza seria: **{best_streak}**")
    if answered_count > 0:
        accuracy = int(round((correct_count / answered_count) * 100))
        st.progress(answered_count / total_all, text=f"Skuteczność: {accuracy}%")


# --- FILTROWANIE PYTAŃ ---
if only_wrong:
    visible_ids = [
        qid
        for qid in st.session_state.question_order
        if qid in answers and not answers[qid]["is_correct"]
    ]
else:
    visible_ids = st.session_state.question_order

if not visible_ids:
    st.title(f"🩺 {st.session_state.source_label}")
    if only_wrong:
        st.info("Nie masz obecnie żadnych błędnie rozwiązanych pytań do powtórki.")
    else:
        st.info("Brak pytań do wyświetlenia.")
    st.stop()

max_idx = len(visible_ids) - 1
st.session_state.current_idx = min(max(0, st.session_state.current_idx), max_idx)
current_pos = st.session_state.current_idx + 1
current_qid = visible_ids[st.session_state.current_idx]
question = st.session_state.questions_map[current_qid]
options = st.session_state.option_orders[current_qid]

nonce = st.session_state.get("session_nonce", 0)
radio_active_key = f"radio_active_{nonce}_{current_qid}"

is_answered = current_qid in answers
pending_selection = st.session_state.get(radio_active_key)
ready_to_check = (not is_answered) and (pending_selection is not None)


# --- BANER UKOŃCZENIA CAŁEGO TESTU ---
is_test_completed = answered_count == total_all and total_all > 0
if is_test_completed:
    final_pct = int(round((correct_count / total_all) * 100))
    if final_pct >= 80 and not st.session_state.get("celebrated_completion", False):
        st.balloons()
        st.session_state.celebrated_completion = True
    st.success(
        f"🏁 Ukończono cały test ({correct_count}/{total_all} poprawnych — {final_pct}%). "
        "Zbiorcze podsumowanie znajdziesz poniżej."
    )


# --- GÓRNY PASEK STATUSU (PIGUŁKI + PASEK POSTĘPU) ---
active_badge = (
    question.get("category")
    if (selected_category == ALL_TOPICS_KEY and uploaded_file is None and question.get("category"))
    else st.session_state.source_label
)
if only_wrong:
    active_badge = f"Powtórka błędów • {active_badge}"

streak_html = (
    f'<span class="pill pill-streak">🔥 Seria: {streak}</span>' if streak > 0 else ""
)
st.markdown(
    f"""
    <div class="top-meta-bar">
        <span class="pill">🩺 {html.escape(active_badge)}</span>
        <div style="display:flex; gap:8px; align-items:center;">
            {streak_html}
            <span class="pill pill-score">✅ {correct_count}/{answered_count}</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.progress(answered_count / total_all if total_all > 0 else 0.0)


# --- SUWAK + LATAJĄCA SIEKIERA ---
if len(visible_ids) > 1:
    st.session_state.nav_slider = current_pos
    st.slider(
        "Nawigacja po pytaniach",
        min_value=1,
        max_value=len(visible_ids),
        key="nav_slider",
        on_change=sync_from_slider,
        label_visibility="collapsed",
    )

render_flying_axe("axe.gif", height_px=44, duration_s=5.5)
st.divider()


# --- KARTA PYTANIA ---
st.markdown(
    f"""
    <div class="question-card">
        <div class="question-number">Pytanie {current_pos} z {len(visible_ids)}</div>
        <p class="question-text">{html.escape(question['question'])}</p>
    </div>
    """,
    unsafe_allow_html=True,
)


# --- KARTY ODPOWIEDZI ---
if is_answered:
    saved = answers[current_qid]
    for opt_letter, opt_text in options:
        is_opt_correct = opt_letter == question["correct_letter"]
        is_opt_selected = opt_letter == saved["selected_letter"]

        if is_opt_correct:
            css_class = "answer-card correct"
            badge = "✅ Prawidłowa" if not is_opt_selected else "✅ Twój wybór"
        elif is_opt_selected:
            css_class = "answer-card wrong"
            badge = "❌ Twój wybór"
        else:
            css_class = "answer-card"
            badge = ""

        badge_html = f'<span class="answer-badge">{badge}</span>' if badge else ""
        st.markdown(
            f'<div class="{css_class}"><span>{html.escape(opt_text)}</span>{badge_html}</div>',
            unsafe_allow_html=True,
        )
else:
    st.radio(
        "Wybierz odpowiedź:",
        options=options,
        index=None,
        format_func=lambda opt: opt[1],
        key=radio_active_key,
        label_visibility="collapsed",
    )


# --- WSKAZÓWKA PONIŻEJ ODPOWIEDZI ---
if question["hint"]:
    with st.expander("💡 Pokaż wskazówkę"):
        st.write(question["hint"])


# --- RESPONSYWNY PASEK AKCJI POD PYTANIEM (W ZASIĘGU KCIUKA) ---
act_col1, act_col2 = st.columns([1, 2])

with act_col1:
    st.button(
        "⬅️ Poprzednie",
        key=f"btn_prev_{nonce}_{current_qid}",
        on_click=go_prev,
        disabled=(st.session_state.current_idx == 0),
        use_container_width=True,
    )

with act_col2:
    if ready_to_check:
        st.button(
            "✅ Sprawdź odpowiedź",
            key=f"btn_check_{nonce}_{current_qid}",
            type="primary",
            on_click=check_answer,
            args=(current_qid, pending_selection[0], question["correct_letter"]),
            use_container_width=True,
        )
    else:
        st.button(
            "Następne pytanie ➡️",
            key=f"btn_next_{nonce}_{current_qid}",
            type="primary"
            if (is_answered and st.session_state.current_idx < max_idx)
            else "secondary",
            on_click=go_next,
            args=(max_idx,),
            disabled=(st.session_state.current_idx == max_idx),
            use_container_width=True,
        )


# --- WYNIK I WYJAŚNIENIE PO SPRAWDZENIU ---
if is_answered:
    saved = answers[current_qid]
    if saved["is_correct"]:
        st.success("✅ Świetnie! Prawidłowa odpowiedź.")
    else:
        st.error(
            f"❌ Błędna odpowiedź. Prawidłowa to: **{question['correct_text']}**"
        )

    if question["explanation"]:
        st.info(f"**Wyjaśnienie:**\n\n{question['explanation']}")
    else:
        st.info("Brak dodatkowego wyjaśnienia dla tego pytania.")

    st.button(
        "🔄 Rozwiąż to pytanie ponownie",
        on_click=retry_question,
        args=(current_qid, radio_active_key),
    )


# --- ROZWIJANA SIATKA PYTAŃ (NAWIGATOR) ---
with st.expander(f"🗺️ Siatka pytań ({answered_count}/{total_all} rozwiązanych)"):
    cols_per_row = 8
    for row_start in range(0, len(visible_ids), cols_per_row):
        row_slice = visible_ids[row_start : row_start + cols_per_row]
        cols = st.columns(cols_per_row)
        for offset, qid in enumerate(row_slice):
            idx = row_start + offset
            num = idx + 1
            if qid in answers:
                icon = "🟢" if answers[qid]["is_correct"] else "🔴"
            else:
                icon = "⚪"
            is_current = idx == st.session_state.current_idx
            cols[offset].button(
                f"{icon}{num}",
                key=f"grid_{nonce}_{idx}_{qid}",
                type="primary" if is_current else "secondary",
                on_click=jump_to,
                args=(idx,),
                use_container_width=True,
            )


# --- ZBIORCZE PODSUMOWANIE PO UKOŃCZENIU CAŁEGO TESTU ---
if is_test_completed:
    st.divider()
    st.header("🏁 Zbiorcze podsumowanie testu")

    final_pct = int(round((correct_count / total_all) * 100))
    m1, m2, m3 = st.columns(3)
    m1.metric("Wynik końcowy", f"{final_pct}%")
    m2.metric("✅ Udało się", f"{correct_count}/{total_all}")
    m3.metric("❌ Nie udało się", f"{wrong_count}/{total_all}")

    correct_items = []
    wrong_items = []
    for pos_idx, qid in enumerate(st.session_state.question_order, start=1):
        q_item = st.session_state.questions_map[qid]
        ans = answers[qid]
        selected_text = dict(q_item["options"]).get(
            ans["selected_letter"], ans["selected_letter"]
        )
        entry = {
            "pos": pos_idx,
            "category": q_item.get("category", ""),
            "question": q_item["question"],
            "selected_text": selected_text,
            "correct_text": q_item["correct_text"],
            "explanation": q_item["explanation"],
        }
        if ans["is_correct"]:
            correct_items.append(entry)
        else:
            wrong_items.append(entry)

    tab_wrong, tab_correct = st.tabs(
        [
            f"❌ Co się nie udało ({len(wrong_items)})",
            f"✅ Co się udało ({len(correct_items)})",
        ]
    )

    with tab_wrong:
        if not wrong_items:
            st.success("🎉 Bezbłędny wynik! Wszystkie pytania rozwiązane poprawnie.")
        else:
            for item in wrong_items:
                with st.container(border=True):
                    if selected_category == ALL_TOPICS_KEY and uploaded_file is None and item["category"]:
                        st.caption(item["category"])
                    st.markdown(f"**Pytanie {item['pos']}:** {item['question']}")
                    st.markdown(f"- ❌ **Twoja odpowiedź:** {item['selected_text']}")
                    st.markdown(f"- ✅ **Prawidłowa odpowiedź:** {item['correct_text']}")
                    if item["explanation"]:
                        st.caption(f"Wyjaśnienie: {item['explanation']}")

    with tab_correct:
        if not correct_items:
            st.warning("Brak poprawnych odpowiedzi w tej próbie.")
        else:
            for item in correct_items:
                with st.container(border=True):
                    if selected_category == ALL_TOPICS_KEY and uploaded_file is None and item["category"]:
                        st.caption(item["category"])
                    st.markdown(f"**Pytanie {item['pos']}:** {item['question']}")
                    st.markdown(f"- ✅ **Twoja odpowiedź:** {item['correct_text']}")
