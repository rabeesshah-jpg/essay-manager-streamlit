import streamlit as st

# Initialize session state
if "topics" not in st.session_state:
    st.session_state.topics = ["" for _ in range(5)]
if "descriptions" not in st.session_state:
    st.session_state.descriptions = ["" for _ in range(5)]

st.title("Essay Topic Manager")

st.subheader("Enter 5 Essay Topics")

# Step 1: Get 5 topics
for i in range(5):
    st.session_state.topics[i] = st.text_input(f"Topic {i+1}", st.session_state.topics[i])

# Step 2: Toggle to show description for selected topic
st.subheader("Essay Descriptions")
selected_topic_index = st.selectbox(
    "Select a topic to view/edit description",
    options=list(range(5)),
    format_func=lambda i: st.session_state.topics[i] if st.session_state.topics[i] else f"Topic {i+1}"
)

# Show only the selected description box
st.session_state.descriptions[selected_topic_index] = st.text_area(
    f"Essay Description for {st.session_state.topics[selected_topic_index] or f'Topic {selected_topic_index+1}'}",
    st.session_state.descriptions[selected_topic_index]
)

# Step 3: Save each essay into its own text file
if st.button("Save Essays"):
    for i in range(5):
        topic = st.session_state.topics[i] or f"Topic_{i+1}"
        description = st.session_state.descriptions[i]
        file_name = f"{topic.replace(' ', '_')}.txt"
        with open(file_name, "w", encoding="utf-8") as f:
            f.write(f"Topic: {topic}\n\n{description}")
    st.success("All essays saved successfully! Each essay has its own text file.")

# Step 4: Ask user if they want to update
st.subheader("Do you want to change any essay topic?")
change = st.radio("Select an option:", ["No", "Yes"])

if change == "Yes":
    essay_to_edit = st.selectbox("Select essay to edit", range(1, 6))
    new_topic = st.text_input("Enter new topic", st.session_state.topics[essay_to_edit - 1])
    new_description = st.text_area("Enter new description", st.session_state.descriptions[essay_to_edit - 1])

    if st.button("Update Essay"):
        # Update session state
        st.session_state.topics[essay_to_edit - 1] = new_topic
        st.session_state.descriptions[essay_to_edit - 1] = new_description

        # Save updated essay into its file
        file_name = f"{new_topic.replace(' ', '_')}.txt"
        with open(file_name, "w", encoding="utf-8") as f:
            f.write(f"Topic: {new_topic}\n\n{new_description}")
        st.success(f"Essay {essay_to_edit} updated successfully! A new text file has been created.")