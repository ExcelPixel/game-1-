import streamlit as st
import pandas as pd
import random

# ==========================================
# 1. APP CONFIGURATION & STYLING
# ==========================================
st.set_page_config(page_title="DECA Finance Master", layout="wide", page_icon="💼")

# Custom CSS to make it feel like a trading terminal
st.markdown("""
<style>
    .metric-box {
        background-color: #0e1117;
        border: 1px solid #30333d;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
    }
    .big-money {
        font-size: 2.5em;
        font-weight: bold;
        color: #00FF00;
        font-family: 'Courier New', monospace;
    }
    .office-status {
        font-size: 1.2em;
        color: #FFD700;
        font-weight: bold;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
    }
    .success-msg {
        padding: 20px;
        background-color: rgba(0, 255, 0, 0.1);
        border-left: 5px solid #00FF00;
        margin-bottom: 20px;
    }
    .error-msg {
        padding: 20px;
        background-color: rgba(255, 0, 0, 0.1);
        border-left: 5px solid #FF0000;
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. SESSION STATE INITIALIZATION
# ==========================================
if 'balance' not in st.session_state:
    st.session_state.balance = 0
if 'office_level' not in st.session_state:
    st.session_state.office_level = "The Basement"
if 'current_question' not in st.session_state:
    st.session_state.current_question = None
if 'last_result' not in st.session_state:
    st.session_state.last_result = None

# ==========================================
# 3. DATASET (Sample from your PDFs)
# ==========================================
# This acts as our "Database". In a real app, this could be a JSON file or SQL DB.
questions_db = [
    # --- FINANCIAL ANALYSIS & ACCOUNTING ---
    {
        "category": "Financial Analysis",
        "question": "Which of the following is a cost of credit?",
        "options": ["Lower prices", "Annual fees", "Credit unions", "Budget credit"],
        "answer": "Annual fees",
        "rationale": "Cost of credit is the extra amount you pay for borrowing money. Annual fees are a direct cost charged by credit card providers."
    },
    {
        "category": "Financial Analysis",
        "question": "What type of variance analysis involves determining the difference between standard costs and actual costs of raw materials?",
        "options": ["Fixed overhead", "Material yield", "Selling price", "Purchase price"],
        "answer": "Purchase price",
        "rationale": "Purchase price variance specifically measures the difference between the standard cost projected and the actual price paid for materials."
    },
    {
        "category": "Financial Analysis",
        "question": "Which financial statement captures the financial condition of the business at a particular moment?",
        "options": ["Income statement", "Cash flow statement", "Balance sheet", "Shareholders' equity"],
        "answer": "Balance sheet",
        "rationale": "A balance sheet summarizes a company's assets, liabilities, and shareholders' equity at a specific point in time."
    },
    
    # --- LAW, ETHICS & RISK ---
    {
        "category": "Law & Ethics",
        "question": "Which of the following is a characteristic of a legally binding contract?",
        "options": ["Must be written and signed", "One party must agree", "Must have expiration date", "Something of value must be exchanged"],
        "answer": "Something of value must be exchanged",
        "rationale": "Consideration (exchange of value) is a requirement for a contract to be legally binding. Not all contracts must be written."
    },
    {
        "category": "Law & Ethics",
        "question": "What type of investment scam involves paying high returns to initial investors using funds from later investors?",
        "options": ["Pump and dump", "Ponzi scheme", "Pyramid scheme", "Phishing"],
        "answer": "Ponzi scheme",
        "rationale": "A Ponzi scheme relies on a constant flow of new investments to pay earlier investors, rather than actual profit generation."
    },

    # --- ECONOMICS ---
    {
        "category": "Economics",
        "question": "What usually decreases when the economy is experiencing a period of contraction?",
        "options": ["Unemployment", "Interest rates", "Consumer spending", "Cost of living"],
        "answer": "Consumer spending",
        "rationale": "During a contraction, consumer confidence drops, leading to reduced spending. Unemployment typically rises."
    },
    {
        "category": "Economics",
        "question": "A country's unemployment rate impacts the economy because unemployed people lose their:",
        "options": ["Individual identity", "Purchasing power", "Absolute advantage", "Corporate connection"],
        "answer": "Purchasing power",
        "rationale": "When people lose jobs, they spend less. This reduction in purchasing power slows down the entire economy."
    },

    # --- SYSTEMS & DATA ---
    {
        "category": "Systems & Data",
        "question": "What is the primary purpose of data-cleansing processes?",
        "options": ["Control intranet access", "Correct non-response errors", "Maintain a useful customer database", "Monitor security breaches"],
        "answer": "Maintain a useful customer database",
        "rationale": "Data cleansing removes duplicates and errors, ensuring the database remains accurate and useful for decision-making."
    },
    {
        "category": "Systems & Data",
        "question": "By using a central data repository for financial information, companies receive:",
        "options": ["Up-to-date data", "Slower query responses", "Less predictability", "Inconsistent data"],
        "answer": "Up-to-date data",
        "rationale": "Central repositories provide a 'single source of truth' ensuring all departments access the most current and consistent data."
    },

    # --- SOFT SKILLS ---
    {
        "category": "Soft Skills",
        "question": "John sees what needs to be done without being told. what personal trait does he possess?",
        "options": ["Honesty", "Creativity", "Empathy", "Initiative"],
        "answer": "Initiative",
        "rationale": "Initiative is the ability to assess and initiate things independently."
    },
    {
        "category": "Soft Skills",
        "question": "When giving constructive criticism, it is important to do so in a _____ manner.",
        "options": ["Public", "Nonthreatening", "Forceful", "Humorous"],
        "answer": "Nonthreatening",
        "rationale": "Feedback is most effective when the recipient does not feel attacked, allowing them to focus on the improvement rather than defense."
    }
]

# ==========================================
# 4. GAME LOGIC FUNCTIONS
# ==========================================
def get_random_question(category="All"):
    if category == "All":
        return random.choice(questions_db)
    else:
        filtered = [q for q in questions_db if q['category'] == category]
        return random.choice(filtered) if filtered else None

def check_answer(user_answer):
    q = st.session_state.current_question
    if user_answer == q['answer']:
        st.session_state.balance += 10000
        st.session_state.last_result = "Correct"
    else:
        st.session_state.last_result = "Incorrect"

def buy_office(level, cost):
    if st.session_state.balance >= cost:
        st.session_state.balance -= cost
        st.session_state.office_level = level
        st.success(f"CONGRATULATIONS! You have upgraded to {level}!")
    else:
        st.error("INSUFFICIENT FUNDS. Keep trading to earn more capital.")

# ==========================================
# 5. UI: SIDEBAR (THE DASHBOARD)
# ==========================================
with st.sidebar:
    st.title("📈 Asset Management")
    st.markdown("---")
    
    # Net Worth Display
    st.markdown("### Net Liquid Assets")
    st.markdown(f'<p class="big-money">${st.session_state.balance:,.0f}</p>', unsafe_allow_html=True)
    
    st.markdown("### Current Real Estate")
    st.markdown(f'<p class="office-status">{st.session_state.office_level}</p>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.caption("DECA Finance Cluster Exam Prep")
    st.caption("v1.0 - The Empire Builder")

# ==========================================
# 6. UI: MAIN AREA (TABS)
# ==========================================
tab1, tab2, tab3 = st.tabs(["⚡ Execute Trades (Quiz)", "🏢 Real Estate Store", "📊 Portfolio"])

# --- TAB 1: THE QUIZ ENGINE ---
with tab1:
    st.header("Market Opportunities")
    
    # Category Filter
    category = st.selectbox("Select Market Sector", ["All", "Financial Analysis", "Law & Ethics", "Economics", "Systems & Data", "Soft Skills"])
    
    # "Next Deal" Button
    if st.button("Sourcing New Deal... (Next Question)"):
        st.session_state.current_question = get_random_question(category)
        st.session_state.last_result = None
        st.rerun()

    # Display Question
    if st.session_state.current_question:
        q = st.session_state.current_question
        
        st.subheader(f"Category: {q['category']}")
        st.markdown(f"**{q['question']}**")
        
        # Display Options as Buttons for fast interaction
        cols = st.columns(2)
        for i, option in enumerate(q['options']):
            if cols[i % 2].button(option, key=option):
                check_answer(option)
                st.rerun()

        # Result Display
        if st.session_state.last_result == "Correct":
            st.markdown(f"""
            <div class="success-msg">
                <h3>✅ DEAL CLOSED. WIRE RECEIVED.</h3>
                <p><strong>+$10,000</strong> added to your account.</p>
                <p><em>Rationale: {q['rationale']}</em></p>
            </div>
            """, unsafe_allow_html=True)
        
        elif st.session_state.last_result == "Incorrect":
            st.markdown(f"""
            <div class="error-msg">
                <h3>❌ DEAL FAILED. OPPORTUNITY LOST.</h3>
                <p>The correct move was: <strong>{q['answer']}</strong></p>
                <p><em>Rationale: {q['rationale']}</em></p>
            </div>
            """, unsafe_allow_html=True)

    else:
        st.info("Click 'Sourcing New Deal' to start trading.")

# --- TAB 2: THE VISUAL EMPIRE STORE ---
with tab2:
    st.header("Real Estate Acquisitions")
    st.write("Reinvest your capital to upgrade your working environment.")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.image("https://images.unsplash.com/photo-1596005554384-d293674c91d7?auto=format&fit=crop&q=80&w=300&h=200", caption="The Basement (Level 1)")
        st.write("**Cost: Free**")
        if st.button("Equip Basement"):
            st.session_state.office_level = "The Basement"
            
    with col2:
        st.image("https://images.unsplash.com/photo-1497215728101-856f4ea42174?auto=format&fit=crop&q=80&w=300&h=200", caption="The Bullpen (Level 2)")
        st.write("**Cost: $50,000**")
        if st.button("Buy Cubicle ($50k)"):
            buy_office("The Bullpen", 50000)

    with col3:
        st.image("https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&q=80&w=300&h=200", caption="The Associate (Level 3)")
        st.write("**Cost: $200,000**")
        if st.button("Buy Office ($200k)"):
            buy_office("The Associate", 200000)

    st.markdown("---")
    
    col4, col5 = st.columns(2)
    with col4:
        st.image("https://images.unsplash.com/photo-1524758631624-e2822e304c36?auto=format&fit=crop&q=80&w=300&h=200", caption="The VP Suite (Level 4)")
        st.write("**Cost: $1,000,000**")
        if st.button("Buy VP Suite ($1M)"):
            buy_office("The VP Suite", 1000000)
            
    with col5:
        st.image("https://images.unsplash.com/photo-1512918760383-5658fc14bc63?auto=format&fit=crop&q=80&w=300&h=200", caption="The Boardroom (Level 5)")
        st.write("**Cost: $10,000,000**")
        if st.button("Buy Penthouse ($10M)"):
            buy_office("The Boardroom", 10000000)

# --- TAB 3: PORTFOLIO STATS ---
with tab3:
    st.header("Performance Metrics")
    st.write("Track your progress toward the corner office.")
    
    # Placeholder for future analytics features
    st.metric(label="Current Liquidity", value=f"${st.session_state.balance:,.0f}")
    st.metric(label="Current Status", value=st.session_state.office_level)
    
    st.progress(min(st.session_state.balance / 10000000, 1.0), text="Progress to Level 5 (Penthouse)")
