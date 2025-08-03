import streamlit as st

st.set_page_config(page_title="Daily Task Organizer", layout="centered")

st.title("📝 Daily Task Organizer")

st.markdown("Organize your day by separating your tasks into completed and incomplete ones.")

# Step 1: Enter checklist
st.subheader("1. Enter your tasks for today:")
tasks_input = st.text_area("Write each task on a new line", height=200, placeholder="Example:\nGo to gym\nStudy Python\nCall mom")
tasks = tasks_input.strip().split('\n') if tasks_input.strip() else []

if tasks:
    st.subheader("2. Mark the completed tasks:")
    completed = []
    incomplete = []

    for task in tasks:
        task = task.strip()
        if task:
            is_done = st.checkbox(f"✅ {task}", key=task)
            if is_done:
                completed.append(task)
            else:
                incomplete.append(task)

    if st.button("🔍 Show Results"):
        st.success("✅ Completed Tasks:")
        if completed:
            for c in completed:
                st.write(f"• {c}")
        else:
            st.write("No tasks completed.")

        st.error("❌ Incomplete Tasks:")
        if incomplete:
            for i in incomplete:
                st.write(f"• {i}")
        else:
            st.write("All tasks completed. Great job! 🎉")
else:
    st.info("Please enter your tasks above to begin.")
