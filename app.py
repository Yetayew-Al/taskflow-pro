import streamlit as st
from datetime import datetime, date
import json

# ================== PAGE CONFIG ==================
st.set_page_config(
    page_title="TaskFlow Pro",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ================== CUSTOM CSS (Professional Look) ==================
st.markdown("""
    <style>
    .main {background-color: #f8fafc;}
    .stApp {background-color: #f8fafc;}
    
    .header {font-size: 42px; font-weight: 700; color: #1e3a8a; margin-bottom: 5px;}
    .subheader {color: #64748b; font-size: 18px;}
    
    .task-card {
        background-color: white;
        padding: 18px;
        border-radius: 16px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        margin-bottom: 12px;
        border-left: 5px solid #3b82f6;
    }
    .completed-card {border-left: 5px solid #10b981;}
    
    .high {border-left-color: #ef4444 !important;}
    .medium {border-left-color: #f59e0b !important;}
    .low {border-left-color: #10b981 !important;}
    
    .stButton>button {border-radius: 8px;}
    </style>
""", unsafe_allow_html=True)

# ================== TITLE ==================
st.markdown('<h1 class="header">TaskFlow Pro</h1>', unsafe_allow_html=True)
st.markdown('<p class="subheader">Professional Task Management</p>', unsafe_allow_html=True)

# Initialize data
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# ================== SIDEBAR ==================
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/000000/task.png", width=80)
    st.title("TaskFlow")
    st.divider()
    
    st.subheader("📊 Statistics")
    total = len(st.session_state.tasks)
    completed = sum(1 for t in st.session_state.tasks if t.get("done"))
    pending = total - completed
    
    col1, col2 = st.columns(2)
    col1.metric("Total", total)
    col2.metric("Completed", completed, delta=completed)
    
    st.progress(completed/total if total > 0 else 0)
    st.caption(f"{completed}/{total} tasks completed")
    
    st.divider()
    if st.button("🗑️ Clear All Tasks", type="secondary"):
        st.session_state.tasks = []
        st.success("All tasks cleared!")

# ================== ADD NEW TASK ==================
st.subheader("➕ Add New Task")
col1, col2, col3, col4 = st.columns([4, 2, 2, 1.5])

with col1:
    task_text = st.text_input("", placeholder="Enter your task here...", key="task_input")

with col2:
    due_date = st.date_input("Due Date", value=date.today(), min_value=date.today())

with col3:
    priority = st.selectbox("Priority", ["High", "Medium", "Low"])

with col4:
    if st.button("Add Task", type="primary", use_container_width=True):
        if task_text.strip():
            st.session_state.tasks.append({
                "id": len(st.session_state.tasks) + 1,
                "text": task_text.strip(),
                "done": False,
                "due": due_date,
                "priority": priority,
                "created": datetime.now().strftime("%Y-%m-%d %H:%M")
            })
            st.success("Task added successfully!")
            st.rerun()
        else:
            st.warning("Please enter a task.")

# ================== FILTERS ==================
st.subheader("📋 All Tasks")
filter_col1, filter_col2 = st.columns([2, 3])
with filter_col1:
    status_filter = st.selectbox("Filter", ["All Tasks", "Pending", "Completed"])
with filter_col2:
    search = st.text_input("Search tasks", placeholder="Search...")

# ================== DISPLAY TASKS ==================
filtered_tasks = st.session_state.tasks

# Apply filters
if status_filter == "Pending":
    filtered_tasks = [t for t in filtered_tasks if not t["done"]]
elif status_filter == "Completed":
    filtered_tasks = [t for t in filtered_tasks if t["done"]]

if search:
    filtered_tasks = [t for t in filtered_tasks if search.lower() in t["text"].lower()]

if not filtered_tasks:
    st.info("No tasks found. Add some tasks to get started!")
else:
    for i, task in enumerate(filtered_tasks):
        card_class = "task-card completed-card" if task["done"] else f"task-card {task['priority'].lower()}"
        
        with st.container():
            st.markdown(f'<div class="{card_class}">', unsafe_allow_html=True)
            
            col1, col2, col3, col4 = st.columns([0.5, 5, 2, 1])
            
            with col1:
                if st.checkbox("", value=task["done"], key=f"check_{i}"):
                    task["done"] = True
                else:
                    task["done"] = False
            
            with col2:
                if task["done"]:
                    st.markdown(f"~~**{task['text']}**~~")
                else:
                    st.markdown(f"**{task['text']}**")
                
                due_str = task["due"].strftime("%B %d, %Y")
                if task["due"] < date.today() and not task["done"]:
                    st.caption(f"⚠️ Overdue • {due_str}")
                else:
                    st.caption(f"📅 {due_str}")
            
            with col3:
                pri_color = {"High": "🔴", "Medium": "🟠", "Low": "🟢"}
                st.caption(f"{pri_color[task['priority']]} **{task['priority']}** Priority")
            
            with col4:
                if st.button("🗑️", key=f"del_{i}"):
                    st.session_state.tasks.remove(task)
                    st.rerun()
            
            st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.divider()
st.markdown("**TaskFlow Pro** • Built with ❤️ using Python & Streamlit")