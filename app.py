import streamlit as st
import plotly.express as px

# ================= PAGE =================
st.set_page_config(page_title="EduGenie AI", page_icon="✨", layout="wide")

# ================= CSS =================
st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
}

/* Center Landing */
.center-box {
    text-align: center;
    margin-top: 100px;
}

/* Title */
.main-title {
    font-size: 3.5rem;
    font-weight: 700;
    color: #111;
}

/* Subtitle */
.subtitle {
    font-size: 1.3rem;
    color: #555;
    margin-top: 10px;
    margin-bottom: 30px;
}

/* Input */
div.stTextInput > div > div > input {
    border-radius: 12px;
    padding: 12px;
    border: 1px solid #ddd;
}

/* Button */
div.stButton > button {
    background-color: black;
    color: white;
    border-radius: 12px;
    padding: 10px 25px;
    font-size: 16px;
    margin-top: 15px;
}

/* Card */
.card {
    background: white;
    padding: 25px;
    border-radius: 15px;
    box-shadow: 0px 5px 15px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

# ================= SESSION =================
if "step" not in st.session_state:
    st.session_state.step = "input"
if "answers" not in st.session_state:
    st.session_state.answers = {}

# ================= DATA =================


explanation = """
# 📘 Introduction to Recursion

The process in which a function calls itself directly or indirectly is called **recursion** and the corresponding function is called a **recursive function**.

- A recursive algorithm takes one step toward the solution and then recursively calls itself to move further.
- The algorithm stops once we reach the solution.
- Since a function may call itself again and again, this process might continue forever.
- So, it is essential to provide a **base case** to terminate recursion.

---

## ⚙️ Steps to Implement Recursion

🔹 **Step 1 – Define a base case**  
Identify the simplest case for which the solution is known. This prevents infinite calls.

🔹 **Step 2 – Define the recursive case**  
Break the problem into smaller subproblems and call the function recursively.

🔹 **Step 3 – Ensure termination**  
Make sure recursion eventually reaches the base case.

🔹 **Step 4 – Combine results**  
Combine solutions of subproblems to solve the original problem.

---

## 🧠 Need of Recursion?

- Helps in building strong logical thinking  
- Solves complex problems by breaking them into smaller parts  
- Forms the base of **Dynamic Programming** and **Divide & Conquer**  
- Useful in problems like:
  - Towers of Hanoi  
  - Tree Traversals (Inorder, Preorder, Postorder)  
  - DFS of Graph  

---

## 🎯 What is Base Condition?

A recursive program stops when it reaches the **base condition**.  
There can be more than one base condition.

👉 Example:  
For `sum(n)` → base case is when **n = 1**

---

## 🧮 Example 1: Sum of Natural Numbers

**Input:** n = 3  
**Output:** 6  
**Explanation:** 1 + 2 + 3 = 6  

**Input:** n = 7  
**Output:** 28  
**Explanation:** 1 + 2 + 3 + 4 + 5 + 6 + 7 = 28  

🔹 **Base Case:**  
If n == 1 → return 1  

🔹 **Recursive Case:**  
sum(n) = n + sum(n-1)

---

## 🧮 Example 2: Factorial of a Number

The factorial of a number n (n ≥ 0) is the product of all positive integers from 1 to n.

🔹 **Formula:**  
n! = n × (n-1)!

🔹 **Base Case:**  
0! = 1  

🔹 **Recursive Case:**  
n! = n × factorial(n-1)
"""

questions = [
    {"id":0,"q":"What is recursion?","opt":{"A":"Function calling itself","B":"Loop only","C":"Conditional statement","D":"Array operation"},"ans":"A"},
    
    {"id":1,"q":"What is the base case in recursion?","opt":{"A":"First call","B":"Stopping condition","C":"Loop condition","D":"Variable"},"ans":"B"},
    
    {"id":2,"q":"What happens if a recursive function has no base case?","opt":{"A":"Stops automatically","B":"Infinite recursion (Stack Overflow)","C":"Runs faster","D":"Returns 0"},"ans":"B"},
    
    {"id":3,"q":"Which data structure is mainly used in recursion?","opt":{"A":"Queue","B":"Stack","C":"Heap","D":"Array"},"ans":"B"},
    
    {"id":4,"q":"Time complexity of recursive Fibonacci (without optimization)?","opt":{"A":"O(n)","B":"O(log n)","C":"O(2^n)","D":"O(n^2)"},"ans":"C"},
    
    {"id":5,"q":"What is tail recursion?","opt":{"A":"Recursion with loop","B":"Recursive call at last step","C":"Multiple recursive calls","D":"No return statement"},"ans":"B"},
    
    {"id":6,"q":"Which problem is NOT suitable for recursion?","opt":{"A":"Tree traversal","B":"Binary search","C":"Simple linear iteration","D":"Backtracking"},"ans":"C"},
    
    {"id":7,"q":"What is the space complexity of recursion?","opt":{"A":"O(1)","B":"O(log n)","C":"Depends on recursion depth","D":"Always O(n^2)"},"ans":"C"},
    
    {"id":8,"q":"Why is recursion expensive compared to iteration?","opt":{"A":"More memory usage due to stack","B":"Slower CPU","C":"Uses arrays","D":"No reason"},"ans":"A"},
    
    {"id":9,"q":"Which technique is used to optimize recursion?","opt":{"A":"Looping","B":"Memoization / Dynamic Programming","C":"Sorting","D":"Searching"},"ans":"B"}
]


# ================= STEP 1 =================
if st.session_state.step == "input":

    st.markdown('<div class="center-box">', unsafe_allow_html=True)

    st.markdown('<div class="main-title">🚀 EduGenie AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Your Personal AI Study Mentor</div>', unsafe_allow_html=True)

    topic = st.text_input("", placeholder="Enter topic (e.g. Recursion, OS, DBMS...)")

    st.caption("✨ AI-powered explanation • Quiz • Analysis • Study Plan")

    if st.button("Generate"):
        st.session_state.step = "learn"
        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

# ================= STEP 2 =================
elif st.session_state.step == "learn":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(explanation)
    st.markdown('</div>', unsafe_allow_html=True)

    
    if st.button("🎯 Start Quiz"):
        st.session_state.step = "quiz"
        st.rerun()

# ================= STEP 3 =================
elif st.session_state.step == "quiz":
    st.subheader("📝 Quiz")

    for q in questions:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.write(f"Q{q['id']+1}: {q['q']}")
        ans = st.radio(
            "Select your answer:",
            list(q["opt"].keys()),
            format_func=lambda x: q["opt"][x],
            key=q["id"],
            index=None
        )
        st.session_state.answers[q["id"]] = ans
        st.markdown('</div>', unsafe_allow_html=True)

    if st.button("📊 Submit"):
        score = 0
        for q in questions:
            if st.session_state.answers.get(q["id"]) == q["ans"]:
                score += 1

        st.session_state.score = score
        st.session_state.step = "analysis"
        st.rerun()

# ================= STEP 4 =================
elif st.session_state.step == "analysis":
    score = st.session_state.score
    total = len(questions)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader(f"🎯 Score: {score}/{total}")
    st.markdown('</div>', unsafe_allow_html=True)

    fig = px.pie(names=["Correct","Wrong"], values=[score,total-score])
    st.plotly_chart(fig)

    if st.button("📅 Study Plan"):
        st.session_state.step = "plan"
        st.rerun()

# ================= STEP 5 =================
elif st.session_state.step == "plan":

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📅 7-Day Recursion Study Plan")

    plan = {
        "Day 1: Basics of Recursion": [
            "Print numbers from 1 to N",
            "Print numbers from N to 1",
            "Sum of first N numbers",
            "Factorial of N",
            "Reverse an array"
        ],
        "Day 2: Parameterized & Functional": [
            "Sum (parameterized)",
            "Sum (functional)",
            "Factorial both ways",
            "Fibonacci",
            "Palindrome"
        ],
        "Day 3: Arrays & Strings": [
            "Check sorted array",
            "Reverse string",
            "Count occurrences",
            "First occurrence",
            "Last occurrence"
        ],
        "Day 4: Subsequences": [
            "Print all subsequences",
            "Sum = K",
            "Count subsequences",
            "Any one subsequence"
        ],
        "Day 5: Subsets": [
            "Subsets",
            "Subsets with duplicates",
            "Combination Sum",
            "Combination Sum II"
        ],
        "Day 6: Backtracking": [
            "Permutations",
            "Permutations II",
            "N-Queens",
            "Rat in Maze"
        ],
        "Day 7: Hard": [
            "Sudoku Solver",
            "Word Search",
            "Palindrome Partition",
            "M-Coloring"
        ]
    }

    for day, qs in plan.items():
        st.markdown(f"### 🔹 {day}")
        for i, q in enumerate(qs, 1):
            st.write(f"{i}) {q}")

    st.markdown('</div>', unsafe_allow_html=True)

    if st.button("🔄 Restart"):
        st.session_state.step = "input"
        st.session_state.answers = {}
        st.rerun()