import streamlit as st

st.title("🎓 Simple Course Advisor")

courses = [
    {"name": "Intro to Programming", "dept": "CS", "credits": 3},
    {"name": "Data Structures", "dept": "CS", "credits": 4},
    {"name": "Calculus I", "dept": "Math", "credits": 4},
    {"name": "English Composition", "dept": "English", "credits": 3},
    {"name": "Statistics", "dept": "Math", "credits": 3}
]

department = st.selectbox(
    "Select Department",
    ["All", "CS", "Math", "English"]
)

keyword = st.text_input("Search by keyword")

if st.button("Show Courses"):
    keyword_lower = keyword.lower()

    for course in courses:
        dept_match = department == "All" or course["dept"] == department
        keyword_match = keyword_lower == "" or keyword_lower in course["name"].lower()

        if dept_match and keyword_match:
            st.write(f"{course['name']} ({course['credits']} credits)")

            if course["credits"] == 4:
                st.write("High workload course")
            else:
                st.write("Regular workload")