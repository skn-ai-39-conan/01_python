"""A Streamlit todo list with file persistence."""

import json
from pathlib import Path

import streamlit as st


TODO_FILE = Path(__file__).with_name("todo_list.json")


def load_todos() -> list[dict[str, str | bool]]:
    """Load todos, including lists saved by the earlier version of this app."""
    if not TODO_FILE.exists():
        return []

    try:
        with TODO_FILE.open("r", encoding="utf-8") as file:
            saved_todos = json.load(file)
    except (json.JSONDecodeError, OSError):
        st.error("저장된 할 일 목록을 읽지 못했습니다.")
        return []

    if not isinstance(saved_todos, list):
        return []

    todos: list[dict[str, str | bool]] = []
    for item in saved_todos:
        if isinstance(item, str):
            todos.append({"text": item, "completed": False})
        elif (
            isinstance(item, dict)
            and isinstance(item.get("text"), str)
            and isinstance(item.get("completed"), bool)
        ):
            todos.append({"text": item["text"], "completed": item["completed"]})
    return todos


def save_todos(todos: list[dict[str, str | bool]]) -> None:
    with TODO_FILE.open("w", encoding="utf-8") as file:
        json.dump(todos, file, ensure_ascii=False, indent=2)


st.set_page_config(page_title="할 일 목록", page_icon="📝")
st.markdown(
    """
    <style>
    .stApp { background-color: #000000; }
    [data-testid="stHeader"] { background-color: rgba(0, 0, 0, 0.85); }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("할 일 목록")
todos = load_todos()

with st.form("add_todo_form", clear_on_submit=True):
    new_todo = st.text_input("새 할 일")
    submitted = st.form_submit_button("추가")

if submitted:
    new_todo = new_todo.strip()
    if new_todo:
        todos.append({"text": new_todo, "completed": False})
        save_todos(todos)
        st.rerun()
    st.warning("할 일을 입력해 주세요.")


def show_todo(index: int, completed: bool) -> None:
    todo_text = str(todos[index]["text"])
    edit_key = f"editing_{index}"

    if st.session_state.get(edit_key, False):
        with st.form(f"edit_form_{index}"):
            edited_text = st.text_input("할 일 수정", value=todo_text, key=f"edit_text_{index}")
            save_col, cancel_col = st.columns(2)
            save_clicked = save_col.form_submit_button("저장")
            cancel_clicked = cancel_col.form_submit_button("취소")
        if save_clicked:
            edited_text = edited_text.strip()
            if edited_text:
                todos[index]["text"] = edited_text
                save_todos(todos)
                st.session_state[edit_key] = False
                st.rerun()
            st.warning("할 일을 입력해 주세요.")
        if cancel_clicked:
            st.session_state[edit_key] = False
            st.rerun()
        return

    text_col, status_col, edit_col, delete_col = st.columns([5, 1.4, 1, 1])
    label = f"~~{todo_text}~~" if completed else todo_text
    text_col.markdown(label)

    if status_col.button("미완료" if completed else "완료", key=f"status_{index}"):
        todos[index]["completed"] = not completed
        save_todos(todos)
        st.rerun()
    if edit_col.button("수정", key=f"edit_{index}"):
        st.session_state[edit_key] = True
        st.rerun()
    if delete_col.button("삭제", key=f"delete_{index}"):
        todos.pop(index)
        save_todos(todos)
        st.rerun()


incomplete_indexes = [i for i, todo in enumerate(todos) if not todo["completed"]]
completed_indexes = [i for i, todo in enumerate(todos) if todo["completed"]]

st.subheader(f"미완료 ({len(incomplete_indexes)})")
if incomplete_indexes:
    for index in incomplete_indexes:
        show_todo(index, completed=False)
else:
    st.caption("미완료 항목이 없습니다.")

st.subheader(f"완료 ({len(completed_indexes)})")
if completed_indexes:
    for index in completed_indexes:
        show_todo(index, completed=True)
else:
    st.caption("완료 항목이 없습니다.")
