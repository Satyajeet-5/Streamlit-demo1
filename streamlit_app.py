
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Streamlit Display Components",
    layout="wide"
)

st.title("Streamlit Display and Rendering Functions")
st.write("Demonstration of different Streamlit output components.")

# --------------------------------
# 1. TEXT AND MARKDOWN
# --------------------------------

st.header("1. Text and Markdown")

st.write("This is normal text using st.write().")

st.text("This is plain text using st.text().")

st.markdown("""
### Markdown Heading

This is **bold text** and this is *italic text*.

- Python
- Java
- C++

> This is a blockquote.
""")

st.html("<h3 style='color:green;'>HTML Rendering</h3>")


# --------------------------------
# 2. MATHEMATICS
# --------------------------------

st.header("2. Mathematical Rendering")

st.latex(r"E = mc^2")

st.markdown(
    r"Inline equation: $A = \pi r^2$"
)

st.latex(
    r"x = \frac{-b \pm \sqrt{b^2-4ac}}{2a}"
)


# --------------------------------
# 3. CODE
# --------------------------------

st.header("3. Code Rendering")

python_code = """
name = "Rahul"
age = 22

print("Name:", name)
print("Age:", age)
"""

st.code(python_code, language="python")

st.code(
    "System.out.println('Hello World');",
    language="java"
)

st.code(
    "console.log('Hello World');",
    language="javascript"
)


# --------------------------------
# 4. JSON
# --------------------------------

st.header("4. JSON Rendering")

data = {
    "name": "Rahul",
    "age": 22,
    "course": "MCA",
    "skills": ["Python", "Java", "SQL"]
}

st.json(data)


# --------------------------------
# 5. TABLES AND DATAFRAMES
# --------------------------------

st.header("5. Table Rendering")

df = pd.DataFrame({
    "Name": ["Rahul", "Amit", "Priya"],
    "Age": [22, 23, 21],
    "Course": ["MCA", "BCA", "MCA"]
})

st.dataframe(df)

st.table(df)


# --------------------------------
# 6. IMAGES
# --------------------------------

st.header("6. Image Rendering")

st.image(
    "https://picsum.photos/800/300",
    caption="Sample Image",
    use_container_width=True
)


# --------------------------------
# 7. AUDIO AND VIDEO
# --------------------------------

st.header("7. Audio and Video Rendering")

st.audio(
    "https://www.w3schools.com/html/horse.mp3"
)

st.video(
    "https://www.w3schools.com/html/mov_bbb.mp4"
)


# --------------------------------
# 8. CHARTS AND GRAPHS
# --------------------------------

st.header("8. Charts and Graphs")

chart_data = pd.DataFrame({
    "Year": [2022, 2023, 2024, 2025],
    "Students": [100, 150, 200, 250]
})

st.line_chart(
    chart_data,
    x="Year",
    y="Students"
)

st.bar_chart(
    chart_data,
    x="Year",
    y="Students"
)

st.area_chart(
    chart_data,
    x="Year",
    y="Students"
)


# --------------------------------
# 9. MATPLOTLIB
# --------------------------------

st.header("9. Matplotlib Rendering")

fig, ax = plt.subplots()

ax.plot(
    [1, 2, 3, 4, 5],
    [10, 20, 15, 30, 25]
)

ax.set_title("Sample Line Graph")
ax.set_xlabel("X Axis")
ax.set_ylabel("Y Axis")

st.pyplot(fig)

plt.close(fig)


# --------------------------------
# 10. PLOTLY
# --------------------------------

st.header("10. Plotly Rendering")

try:
    import plotly.express as px

    fig = px.bar(
        x=["Python", "Java", "C++"],
        y=[80, 60, 40],
        labels={
            "x": "Language",
            "y": "Popularity"
        },
        title="Programming Languages"
    )

    st.plotly_chart(fig)

except ImportError:
    st.info("Install Plotly using pip install plotly")


# --------------------------------
# 11. GRAPHVIZ
# --------------------------------

st.header("11. Graphviz Rendering")

graph = """
digraph {
    A -> B
    B -> C
    C -> D
}
"""

st.graphviz_chart(graph)


# --------------------------------
# 12. VEGA-LITE
# --------------------------------

st.header("12. Vega-Lite Rendering")

vega_data = pd.DataFrame({
    "Language": ["Python", "Java", "C++"],
    "Popularity": [90, 70, 50]
})

st.vega_lite_chart(
    vega_data,
    {
        "mark": "bar",
        "encoding": {
            "x": {
                "field": "Language",
                "type": "nominal"
            },
            "y": {
                "field": "Popularity",
                "type": "quantitative"
            }
        }
    }
)
