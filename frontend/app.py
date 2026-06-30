import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Personal Productivity Agent",
    page_icon="📋",
    layout="wide"
)

st.title("📋 Personal Productivity Agent")
st.write("Manage your daily tasks efficiently.")

st.divider()
response = requests.get(f"{API_URL}/tasks")

if response.status_code == 200:

    tasks = response.json()

    pending_tasks = [t for t in tasks if not t["completed"]]
    completed_tasks = [t for t in tasks if t["completed"]]

    st.subheader("📊 Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("📋 Total", len(tasks))
    col2.metric("⏳ Pending", len(pending_tasks))
    col3.metric("✅ Done", len(completed_tasks))

    st.divider()
# -------------------------------
# ADD TASK
# -------------------------------

st.subheader("➕ Add New Task")

with st.form("task_form", clear_on_submit=True):

    title = st.text_input("Task Title")

    description = st.text_area("Description")

    priority = st.selectbox(
        "Priority",
        ["Low", "Medium", "High"]
    )

    category = st.text_input("Category")

    submit = st.form_submit_button("Add Task")

if submit:

    response = requests.post(
        f"{API_URL}/tasks",
        json={
            "title": title,
            "description": description,
            "priority": priority,
            "category": category,
            "due_date": None
        }
    )

    if response.status_code == 200:
        st.success("✅ Task Added Successfully!")
    else:
        st.error("❌ Failed to Add Task")

st.divider()
response = requests.get(f"{API_URL}/tasks")

if response.status_code == 200:

    tasks = response.json()

    pending_tasks = [t for t in tasks if not t["completed"]]
    completed_tasks = [t for t in tasks if t["completed"]]



    # -------------------------
    # Pending Tasks
    # -------------------------

    st.subheader("📌 Pending Tasks")

    if len(pending_tasks) == 0:
        st.success("No Pending Tasks 🎉")

    for task in pending_tasks:

     with st.container(border=True):

        st.markdown(f"**📋 {task['title']}**")
        st.caption(task["description"])

        col1, col2 = st.columns(2)

        if task["priority"] == "High":
            col1.error("🔴 High")
        elif task["priority"] == "Medium":
            col1.warning("🟡 Medium")
        else:
            col1.success("🟢 Low")

        col2.info(f"📁 {task['category']}")

        c1, c2 = st.columns(2)

        if c1.button("✅ Complete", key=f"complete_{task['id']}"):

            requests.patch(
                f"{API_URL}/tasks/{task['id']}/complete"
            )

            st.rerun()

        if c2.button("🗑 Delete", key=f"delete_{task['id']}"):

            requests.delete(
                f"{API_URL}/tasks/{task['id']}"
            )

            st.rerun()

        st.divider()
    # -------------------------
    # Completed Tasks
    # -------------------------

    st.subheader("✅ Completed Tasks")

    if len(completed_tasks) == 0:
        st.info("No Completed Tasks")

    for task in completed_tasks:

        with st.container(border=True):

            st.markdown(f"### {task['title']}")

        st.write(task["description"])

        if st.button(
            "🗑 Delete",
            key=f"completed_delete_{task['id']}"
        ):

            requests.delete(
                f"{API_URL}/tasks/{task['id']}"
            )

            st.rerun()

        st.divider()
else:

    st.error("Could not connect to backend.")
# -------------------------------
# VIEW TASKS
# -------------------------------

st.divider()
st.divider()

st.subheader("🤖 AI Productivity Assistant")

if st.button("📝 Generate End of Day Summary"):

    response = requests.get(
        f"{API_URL}/ai/end-of-day-summary"
    )

    if response.status_code == 200:

        data = response.json()

        st.success("Summary Generated!")

        st.markdown(data["summary"])

    else:

        st.error("Failed to generate summary.")

if st.button("📅 Plan Tomorrow"):

    response = requests.get(
        f"{API_URL}/ai/tomorrow-plan"
    )

    if response.status_code == 200:

        data = response.json()

        st.success("Tomorrow's Plan Generated!")

        st.markdown(data["plan"])

    else:

        st.error("Failed to generate tomorrow's plan.")


if st.button("💡 Productivity Tips"):

    response = requests.get(
        f"{API_URL}/ai/productivity-tips"
    )

    if response.status_code == 200:

        data = response.json()

        st.success("Productivity Tips Generated!")

        st.markdown(data["tips"])

    else:

        st.error("Failed to generate productivity tips.")