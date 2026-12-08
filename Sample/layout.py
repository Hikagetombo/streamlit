import streamlit as st
import time

with st.sidebar:
    st.write("## Selectbox")
    # Add a selectbox to the sidebar:
    add_selectbox = st.selectbox(
        'How would you like to be contacted?',
        ('Email', 'Home phone', 'Mobile phone')
    )

    # Add a slider to the sidebar:
    st.write("## Slider")
    add_slider = st.slider(
        'Select a range of values',
        0.0, 100.0, (25.0, 75.0)
    )

# 本体部分の列を2分割し左右のカラムにウィジェットを配置する
left_column, right_column = st.columns(2)
# You can use a column just like st.sidebar:
with left_column:
    st.write("## Button")
    st.button('Press me!')

# Or even better, call Streamlit functions inside a "with" block:
with right_column:
    st.write('## Radio')
    chosen = st.radio(
        'Sorting hat',
        ("Gryffindor", "Ravenclaw", "Hufflepuff", "Slytherin"))
    st.write(f"You are in {chosen} house!")

st.write("## Progress bar")
button = st.button("Run")
if button:
    'Starting a long computation...'
    # Add a placeholder
    latest_iteration = st.empty()
    bar = st.progress(0)

    for i in range(100):
        # Update the progress bar with each iteration.
        latest_iteration.text(f'Iteration {i+1}')
        bar.progress(i + 1)
        time.sleep(0.1)

    '...and now we\'re done!'