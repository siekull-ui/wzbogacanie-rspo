import io
import random
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Quiz Platform", page_icon="📝", layout="centered")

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

SAMPLE_DATA = [
    {
        "Pytanie": "Która struktura w komórce eukariotycznej odpowiada głównie za produkcję ATP w procesie oddychania tlenowego?",
        "ODP A": "Aparat Golgiego",
        "ODP B": "Mitochondrium",
        "ODP C": "Rybosom",
        "ODP D": "Lizosom",
        "ODP E": "Peroksysom",
        "ODPOWIEDŹ PRAWIDŁOWA": "B",
        "WSKAZÓWKA": "Ta organella posiada własne DNA i podwójną błonę.",
        "WYJAŚNIENIE": "Mitochondrium jest centrum energetycznym komórki, w którym zachodzi cykl Krebsa i łańcuch oddechowy generujący ATP. Aparat Golgiego modyfikuje i sortuje białka, rybosomy syntetyzują białka, lizosomy odpowiadają za trawienie wewnątrzkomórkowe, a peroksysomy neutralizują nadtlenek wodoru.",
    },
    {
        "Pytanie": "Który protokół odpowiada za szyfrowaną transmisję stron internetowych w przeglądarce?",
        "ODP A": "FTP",
        "ODP B": "HTTP",
        "ODP C": "HTTPS",
        "ODP D": "SMTP",
        "ODP E": "",
        "ODPOWIEDŹ PRAWIDŁOWA": "C",
        "WSKAZÓWKA": "Zwróć uwagę na literę oznaczającą warstwę bezpieczeństwa (Secure).",
        "WYJAŚNIENIE": "HTTPS wykorzystuje szyfrowanie TLS/SSL do ochrony danych przesyłanych między przeglądarką a serwerem. HTTP przesyła dane jawnym tekstem, FTP służy do transferu plików, a SMTP do wysyłania poczty elektronicznej.",
    },
    {
        "Pytanie": "Jaki pierwiastek chemiczny dominuje objętościowo w ziemskiej atmosferze?",
        "ODP A": "Azot",
        "ODP B": "Tlen",
        "ODP C": "Argon",
        "ODP D": "Dwutlenek węgla",
        "ODP E": "Wodór",
        "ODPOWIEDŹ PRAWIDŁOWA": "A",
        "WSKAZÓWKA": "Stanowi około 78% objętości suchego powietrza.",
        "WYJAŚNIENIE": "Azot stanowi około 78% objętości atmosfery Ziemi. Tlen to ok. 21%, argon poniżej 1%, dwutlenek węgla ok. 0,04%, a wodór występuje jedynie w ilościach śladowych.",
    },
]


def clean_cell(value) -> str:
    if pd.isna(value):
        return ""
    text = str(value).strip()
    return "" if text.lower() == "nan" else text


def parse_dataframe(df: pd.DataFrame):
    """Waliduje kolumny i parsuje wiersze na spójną strukturę pytań."""
    df = df.copy()
    df.columns = [str(col).strip() for col in df.columns]

    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        return None, [f"Brakujące wymagane kolumny: {', '.join(missing)}"]

    questions = []
    warnings = []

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
                f"Wiersz {idx + 2}: pominięto (mniej niż 2 niepuste odpowiedzi)."
            )
            continue

        if normalized_correct not in valid_letters:
            warnings.append(
                f"Wiersz {idx + 2}: pominięto (nieprawidłowy klucz odpowiedzi '{raw_correct}' lub pusta kolumna ODP {normalized_correct})."
            )
            continue

        questions.append(
            {
                "id": len(questions),
                "question": q_text,
                "options": options,
                "correct_letter": normalized_correct,
                "correct_text": valid_letters[normalized_correct],
                "hint": clean_cell(row["WSKAZÓWKA"]),
                "explanation": clean_cell(row["WYJAŚNIENIE"]),
            }
        )

    if not questions:
        return None, warnings or ["Plik nie zawiera żadnych poprawnych pytań."]

    return questions, warnings


def build_template_excel() -> bytes:
    df_template = pd.DataFrame(SAMPLE_DATA, columns=REQUIRED_COLUMNS)
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df_template.to_excel(writer, index=False, sheet_name="Pytania")
    return buffer.getvalue()


def clear_radio_keys():
    for key in list(st.session_state.keys()):
        if key.startswith("radio_active_") or key.startswith("radio_locked_"):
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


def init_quiz_session(questions, source_id: str):
    shuffle_q = st.session_state.get("shuffle_questions", False)
    shuffle_a = st.session_state.get("shuffle_answers", False)

    clear_radio_keys()
    st.session_state.source_id = source_id
    st.session_state.questions = questions
    st.session_state.questions_map = {q["id"]: q for q in questions}
    st.session_state.question_order = generate_question_order(questions, shuffle_q)
    st.session_state.option_orders = generate_option_orders(questions, shuffle_a)
    st.session_state.answers = {}
    st.session_state.current_idx = 0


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
        st.session_state.answers = {}
        st.session_state.current_idx = 0
        st.session_state.only_wrong = False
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


def check_answer(qid: int, chosen_letter: str, correct_letter: str):
    st.session_state.answers[qid] = {
        "selected_letter": chosen_letter,
        "is_correct": chosen_letter == correct_letter,
    }


def retry_question(qid: int):
    if qid in st.session_state.answers:
        del st.session_state.answers[qid]
    active_key = f"radio_active_{qid}"
    if active_key in st.session_state:
        del st.session_state[active_key]


# --- PASEK BOCZNY: WGRYWANIE PLIKU ---
with st.sidebar:
    st.header("📂 Baza pytań")

    uploaded_file = st.file_uploader(
        "Wgraj plik Excel (.xlsx)",
        type=["xlsx"],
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
    file_sig = f"{uploaded_file.name}_{uploaded_file.size}"
    if st.session_state.get("source_id") != file_sig:
        try:
            raw_df = pd.read_excel(uploaded_file, dtype=str)
            parsed_q, parse_warnings = parse_dataframe(raw_df)
            if parsed_q is None:
                for err in parse_warnings:
                    st.error(err)
                st.stop()
            st.session_state.excel_uploaded = True
            st.session_state.only_wrong = False
            init_quiz_session(parsed_q, file_sig)
            st.session_state.last_warnings = parse_warnings
        except Exception as exc:
            st.error(f"Nie udało się odczytać pliku Excel: {exc}")
            st.stop()
    with st.sidebar:
        st.success(f"Aktywny plik: {uploaded_file.name}")
else:
    if st.session_state.get("excel_uploaded", False):
        st.title("📝 Quiz")
        st.info(
            "Plik Excel został usunięty. Wgraj kolejny plik (.xlsx) w pasku bocznym, aby kontynuować."
        )
        st.stop()
    elif st.session_state.get("source_id") != "default_sample":
        sample_df = pd.DataFrame(SAMPLE_DATA, columns=REQUIRED_COLUMNS)
        parsed_q, _ = parse_dataframe(sample_df)
        init_quiz_session(parsed_q, "default_sample")
        st.session_state.last_warnings = []


# --- PASEK BOCZNY: USTAWIENIA I STATYSTYKI ---
total_all = len(st.session_state.questions)
answers = st.session_state.answers
answered_count = len(answers)
correct_count = sum(1 for a in answers.values() if a["is_correct"])
wrong_count = answered_count - correct_count

with st.sidebar:
    if st.session_state.get("last_warnings"):
        with st.expander("⚠️ Uwagi do wgranego pliku"):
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
    st.title("📝 Quiz")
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

is_answered = current_qid in answers
pending_selection = st.session_state.get(f"radio_active_{current_qid}")
ready_to_check = (not is_answered) and (pending_selection is not None)


# --- BANER UKOŃCZENIA CAŁEGO TESTU ---
is_test_completed = answered_count == total_all and total_all > 0
if is_test_completed:
    final_pct = int(round((correct_count / total_all) * 100))
    st.success(
        f"🏁 Ukończono cały test ({correct_count}/{total_all} poprawnych — {final_pct}%). "
        "Zbiorcze podsumowanie co się udało i co się nie udało znajdziesz poniżej."
    )


# --- GÓRNA NAWIGACJA (SUWAK + DYNAMICZNY PRZYCISK SPRAWDŹ / NASTĘPNE) ---
header_label = "Tryb powtórki błędów" if only_wrong else "Quiz"
st.caption(
    f"{header_label} • Pytanie {current_pos} z {len(visible_ids)} | "
    f"Rozwiązane: {answered_count}/{total_all} | Poprawne: {correct_count}"
)

nav_col1, nav_col2, nav_col3 = st.columns([1.3, 3.8, 1.3], vertical_alignment="center")

with nav_col1:
    st.button(
        "⬅️ Poprzednie",
        on_click=go_prev,
        disabled=(st.session_state.current_idx == 0),
        use_container_width=True,
    )

with nav_col2:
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
    else:
        st.markdown(
            "<div style='text-align:center; font-weight:600;'>Pytanie 1 z 1</div>",
            unsafe_allow_html=True,
        )

with nav_col3:
    if ready_to_check:
        st.button(
            "✅ Sprawdź",
            key=f"btn_check_{current_qid}",
            type="primary",
            on_click=check_answer,
            args=(current_qid, pending_selection[0], question["correct_letter"]),
            use_container_width=True,
        )
    else:
        st.button(
            "Następne ➡️",
            key=f"btn_next_{current_qid}",
            type="primary" if (is_answered and st.session_state.current_idx < max_idx) else "secondary",
            on_click=go_next,
            args=(max_idx,),
            disabled=(st.session_state.current_idx == max_idx),
            use_container_width=True,
        )

st.divider()


# --- GŁÓWNE OKNO PYTANIA ---
st.subheader(f"Pytanie {current_pos}")
st.markdown(f"#### {question['question']}")

if is_answered:
    saved = answers[current_qid]
    saved_idx = next(
        (i for i, opt in enumerate(options) if opt[0] == saved["selected_letter"]),
        0,
    )
    st.radio(
        "Wybierz odpowiedź:",
        options=options,
        index=saved_idx,
        format_func=lambda opt: opt[1],
        disabled=True,
        key=f"radio_locked_{current_qid}_{saved_idx}",
        label_visibility="collapsed",
    )
else:
    st.radio(
        "Wybierz odpowiedź:",
        options=options,
        index=None,
        format_func=lambda opt: opt[1],
        key=f"radio_active_{current_qid}",
        label_visibility="collapsed",
    )

# --- WSKAZÓWKA PONIŻEJ ODPOWIEDZI ---
if question["hint"]:
    with st.expander("💡 Pokaż wskazówkę"):
        st.write(question["hint"])

# --- WYNIK I WYJAŚNIENIE PO SPRAWDZENIU ---
if is_answered:
    saved = answers[current_qid]
    if saved["is_correct"]:
        st.success("✅ Prawidłowa odpowiedź!")
    else:
        st.error(
            f"❌ Błędna odpowiedź. Prawidłowa odpowiedź to: **{question['correct_text']}**"
        )

    if question["explanation"]:
        st.info(f"**Wyjaśnienie:**\n\n{question['explanation']}")
    else:
        st.info("Brak dodatkowego wyjaśnienia dla tego pytania.")

    st.button(
        "🔄 Rozwiąż to pytanie ponownie",
        on_click=retry_question,
        args=(current_qid,),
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
                    st.markdown(f"**Pytanie {item['pos']}:** {item['question']}")
                    st.markdown(f"- ✅ **Twoja odpowiedź:** {item['correct_text']}")
