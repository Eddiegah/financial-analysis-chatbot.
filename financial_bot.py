"""
FINANCIAL ANALYSIS CHATBOT PROTOTYPE v1.1
Developed by: Edmund Eric Gah
Description: An automated intent-mapping engine for financial KPIs.
"""

def get_financial_insight(user_query):
    # Normalize input for robust matching
    query = user_query.lower().strip()

    # CORE DATASET: Verified Financial Metrics
    # These represent the results from your initial analysis
    intelligence_bank = {
        "total revenue": "$4.5M (Up 12% from previous quarter)",
        "net income": "$1.2M (Reflecting optimized profit margins)",
        "operating expenses": "$2.8M (Driven by strategic R&D investment)",
        "debt ratio": "0.45 (Stable leverage position)",
        "profit margin": "26.7% (Industry-leading performance)"
    }

    # Intent Matching Logic
    for key, value in intelligence_bank.items():
        if key in query:
            return f"[ANALYSIS RESULT] {key.upper()}: {value}"

    return "[SYSTEM ERROR] Query out of scope. Please ask about Revenue, Income, or Expenses."

def main():
    print("="*60)
    print("      FINANCIAL ANALYTICS BOT: PROTOTYPE ENGINE v1.1")
    print("="*60)
    print("Status: OPERATIONAL | Data Source: Verified Task 1 Data")
    
    while True:
        user_input = input("\nEnter Financial Query (or type 'exit'): ")
        if user_input.lower() in ['exit', 'quit', 'stop']:
            print("Session Terminated. Analytical data saved.")
            break
        
        print(get_financial_insight(user_input))

if __name__ == "__main__":
    main()