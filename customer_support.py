from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

# Set up the FREE local AI model
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0.5  # Lower for more consistent support responses
)

def classify_ticket(customer_query):
    """Agent 1: Classify the support ticket"""
    print("\n🏷️ CLASSIFIER AGENT analyzing ticket...")
    
    prompt = [
        SystemMessage(content="""You are a support ticket classifier. 
        Categorize tickets as: TECHNICAL, BILLING, or ACCOUNT.
        Also assign priority: LOW, MEDIUM, or HIGH.
        
        Respond in this format:
        CATEGORY: [category]
        PRIORITY: [priority]
        REASON: [brief reason]"""),
        HumanMessage(content=f"Customer Query: {customer_query}")
    ]
    
    response = llm.invoke(prompt)
    print(response.content)
    return response.content

def resolve_ticket(customer_query, classification):
    """Agent 2: Try to resolve the ticket"""
    print("\n🔧 RESOLVER AGENT finding solution...")
    
    prompt = [
        SystemMessage(content="""You are a helpful customer support agent.
        Provide clear, professional solutions to customer problems.
        Be empathetic and specific.
        
        If the issue is too complex, start with 'ESCALATE:' and explain why."""),
        HumanMessage(content=f"""
        Customer Query: {customer_query}
        Classification: {classification}
        
        Provide a solution or escalate if needed.
        """)
    ]
    
    response = llm.invoke(prompt)
    print(response.content)
    return response.content

def quality_check(customer_query, solution):
    """Agent 3: Check solution quality"""
    print("\n✅ QUALITY CHECKER reviewing solution...")
    
    prompt = [
        SystemMessage(content="""You are a quality assurance agent.
        Review if the solution properly addresses the customer's issue.
        
        Respond with either:
        APPROVED: [brief comment]
        OR
        NEEDS IMPROVEMENT: [what's missing]"""),
        HumanMessage(content=f"""
        Customer Query: {customer_query}
        Proposed Solution: {solution}
        
        Review this solution.
        """)
    ]
    
    response = llm.invoke(prompt)
    print(response.content)
    return response.content

def escalate_ticket(customer_query, reason):
    """Agent 4: Handle escalation"""
    print("\n🚨 ESCALATION AGENT preparing handoff...")
    
    prompt = [
        SystemMessage(content="""You are an escalation coordinator.
        Create a clear brief for human support team."""),
        HumanMessage(content=f"""
        Customer Query: {customer_query}
        Escalation Reason: {reason}
        
        Create a brief for the human support team.
        """)
    ]
    
    response = llm.invoke(prompt)
    print(response.content)
    return response.content

# Main Support System
def handle_support_ticket(ticket_id, customer_query):
    """Main function that coordinates all agents"""
    print(f"\n{'='*60}")
    print(f"🎫 PROCESSING TICKET #{ticket_id}")
    print(f"{'='*60}")
    print(f"Customer Query: {customer_query}")
    
    # Step 1: Classify
    classification = classify_ticket(customer_query)
    
    # Step 2: Try to resolve
    solution = resolve_ticket(customer_query, classification)
    
    # Check if escalation is needed
    if solution.startswith("ESCALATE:"):
        escalation_brief = escalate_ticket(customer_query, solution)
        print(f"\n{'='*60}")
        print("⚠️ TICKET ESCALATED TO HUMAN SUPPORT")
        print(f"{'='*60}")
    else:
        # Step 3: Quality check
        qa_result = quality_check(customer_query, solution)
        print(f"\n{'='*60}")
        print("✅ TICKET RESOLVED")
        print(f"{'='*60}")

# Test with sample tickets
if __name__ == "__main__":
    print("🤖 CUSTOMER SUPPORT MULTI-AGENT SYSTEM")
    print("="*60)
    
    # Test Ticket 1
    handle_support_ticket(
        "T-001",
        "I can't log into my account. I tried resetting my password but didn't receive the email."
    )
    
    print("\n\n")
    
    # Test Ticket 3 - YOUR CUSTOM TICKET
    handle_support_ticket(
        "T-003",
        "The app keeps crashing when I try to upload photos. This has been happening for 3 days!"
    )



    print("\n\n")
    
    # Test Ticket 2
    handle_support_ticket(
        "T-002",
        "I was charged twice for my subscription this month. Can I get a refund?"
    )