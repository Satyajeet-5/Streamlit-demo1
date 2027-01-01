
import streamlit as st

st.set_page_config(
    page_title="Markdown Chatbot",
    layout="wide"
)

st.title("AI Chatbot")

# User message
with st.chat_message("user"):
    st.markdown("Explain Python with an example.")

# AI response
response = """
# Python Programming Language

Python is a **high-level programming language**.
It is widely used in AI, machine learning and web development.

## Features of Python

- Easy to learn
- Open source
- Object-oriented
- Large library ecosystem

## Python Code Example

Here is a simple Python program:

```python
name = "Rahul"
age = 22

print("Name:", name)
print("Age:", age)
```

## Expected Output

```text
Name: Rahul
Age: 22
```

## Comparison Table

| Feature | Description |
|---|---|
| Language | Python |
| Type | High-level |
| Application | AI, Web Development |

## Mathematical Expression

The area of a rectangle is:

$$
Area = Length \\times Width
$$

**Conclusion:** Python is a versatile programming language.
"""

with st.chat_message("assistant"):
    st.markdown(response)
