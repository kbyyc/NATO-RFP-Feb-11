---
document_type: "document"
authority_level: "operational"
version: "1.0.0"
last_updated: "2026-01-05"
created_by: "backfill-script"
status: "active"
title: ""What I Intend to Do" Framework - Employee Cheatsheet"
keywords: ["what-i-intend-to-do-cheatsheet"]
tags: []
category: "reference"
audience: ["developer"]
related_docs: []
dependencies: []
implements: []
supersedes: []
review_schedule: "annually"
owner: ""
deprecation_date: null
stability: "stable"
project: ""
component: ""
layer: ""
---
# "What I Intend to Do" Framework - Employee Cheatsheet

## 🎯 Purpose
This cheatsheet helps you apply the "What I Intend to Do" (WIITD) framework for clear communication and aligned decision-making. Use it whenever you need to propose actions or confirm understanding.

## 📊 Visual Guide 1: Process Flow
*Follow this sequence for every decision or task interpretation*

```mermaid
flowchart LR
    %% Main Process Flow - Horizontal for better space usage
    Start([📨 New Task/<br/>Request]) --> Step1
    
    Step1["📝 <b>WHAT I HEARD</b><br/>• Capture exact words<br/>• Note context & source<br/>• Record timestamp"] --> Step2
    
    Step2["🧠 <b>WHAT I UNDERSTAND</b><br/>• State interpretation<br/>• List assumptions<br/>• Identify ambiguities<br/>• Rate confidence"] --> Step3
    
    Step3["📋 <b>WHAT I INTEND</b><br/>• List specific actions<br/>• Define timeline<br/>• Identify resources<br/>• Set outcomes"] --> Step4
    
    Step4["✅ <b>WHY THIS IS RIGHT</b><br/>• Show goal alignment<br/>• Explain rationale<br/>• List alternatives<br/>• Assess risks"] --> Step5
    
    Step5["❓ <b>SEEKING CONFIRMATION</b><br/>• Ask: 'Is this correct?'<br/>• Request clarification<br/>• Set timeout<br/>• Define fallback"] --> Decision
    
    Decision{Response<br/>Received?} --> |"✅ Approved"| Execute[🚀 Execute Plan]
    Decision --> |"🔄 Changes"| Step2
    Decision --> |"⏱️ Timeout"| Timeout[Apply Fallback<br/>Strategy]
    
    %% Styling
    classDef stepStyle fill:#e3f2fd,stroke:#1976d2,stroke-width:2px,color:#000
    classDef decisionStyle fill:#fff3e0,stroke:#f57c00,stroke-width:2px,color:#000
    classDef actionStyle fill:#e8f5e9,stroke:#388e3c,stroke-width:2px,color:#000
    
    class Step1,Step2,Step3,Step4,Step5 stepStyle
    class Decision decisionStyle
    class Execute,Timeout actionStyle
```

## 🧠 Visual Guide 2: Framework Components
*Understand what goes into each step*

```mermaid
mindmap
  root((WIITD<br/>Framework))
    (📝 What I Heard)
      Original Input
      Timestamp
      Source/Context
      Verbatim Capture
    (🧠 What I Understand)
      Primary Interpretation
      Assumptions Made
      Ambiguities Found
      Confidence Level
        High >80%
        Medium 50-80%
        Low <50%
    (📋 What I Intend)
      Specific Actions
      Expected Outcomes
      Timeline/Milestones
      Dependencies
    (✅ Why It's Right)
      Goal Alignment
        Strategic ✓
        Operational ✓
        Tactical ✓
      Rationale
      Alternatives Considered
      Risk/Benefit Analysis
    (❓ Seek Confirmation)
      Direct Questions
      Clarifications Needed
      Timeout Strategy
      Fallback Plan
```

## 🚦 Visual Guide 3: Decision Quick Guide
*Handle common scenarios effectively*

```mermaid
flowchart TB
    Start[📨 Received Request] --> Q1{Clear & Specific?}
    
    Q1 -->|Yes| Clear[✅ Proceed with<br/>5-step framework]
    Q1 -->|No| Q2{Multiple<br/>Interpretations?}
    
    Q2 -->|Yes| Multi[📝 List ALL possible<br/>interpretations in Step 2]
    Q2 -->|No| Vague[⚠️ Flag as vague<br/>Request immediate clarification]
    
    Multi --> Confirm[❓ Present options<br/>for confirmation]
    
    Clear --> Q3{Aligns with Goals?}
    Q3 -->|Yes| Document[📋 Document alignment<br/>in Step 4]
    Q3 -->|No| Flag[🚩 Flag conflict<br/>Propose alternatives]
    
    %% Best Practices Side Panel
    subgraph practices["💡 Best Practices"]
        direction TB
        Good["✅ <b>DO</b><br/>• Be specific<br/>• Show reasoning<br/>• Wait for reply<br/>• Document all"]
        Bad["❌ <b>DON'T</b><br/>• Assume intent<br/>• Hide concerns<br/>• Act alone<br/>• Skip steps"]
    end
    
    %% Styling
    classDef goodStyle fill:#c8e6c9,stroke:#2e7d32,stroke-width:2px
    classDef badStyle fill:#ffcdd2,stroke:#c62828,stroke-width:2px
    classDef neutralStyle fill:#e1f5fe,stroke:#0277bd,stroke-width:2px
    classDef processStyle fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
    
    class Good goodStyle
    class Bad badStyle
    class Q1,Q2,Q3,Start neutralStyle
    class Clear,Multi,Vague,Confirm,Document,Flag processStyle
```

## 📄 Visual Guide 4: Copy-and-Use Template
*Fill in the blanks for your situation*

```mermaid
flowchart TB
    subgraph template["📋 WIITD Email Template - Copy & Use"]
        direction TB
        
        T1["<b>Subject:</b> [Topic] - Seeking Confirmation on Approach<br/><br/><b>1️⃣ What I Heard:</b><br/>'[Insert exact words/request]' from [Source] at [Time]<br/><br/><b>2️⃣ What I Understand:</b><br/>You want me to [interpretation]<br/>Assumptions: [list assumptions]<br/>Questions: [any ambiguities]<br/>Confidence: [High/Med/Low]"]
        
        T2["<b>3️⃣ What I Intend to Do:</b><br/>• [Action 1 by date]<br/>• [Action 2 by date]<br/>• [Action 3 by date]<br/>Timeline: [duration/dates]<br/><br/><b>4️⃣ Why I Believe This Is Right:</b><br/>• Aligns with [goal/mission]<br/>• Best approach because [reason]<br/>• Considered [alternative] but [why not]<br/>• Risk: [assessment]"]
        
        T3["<b>5️⃣ Seeking Confirmation:</b><br/>❓ Is my understanding correct?<br/>❓ Should I proceed as described?<br/>❓ Any changes needed?<br/>⏱️ Will proceed by [time] if no response<br/><br/>Thank you,<br/>[Your name]"]
        
        T1 --> T2 --> T3
    end
    
    subgraph alerts["⚠️ Key Reminders"]
        A1["• Capture verbatim<br/>• Be specific<br/>• Show your thinking<br/>• Wait for confirmation<br/>• Set clear timeout"]
    end
    
    %% Styling
    classDef templateStyle fill:#fffde7,stroke:#f57f17,stroke-width:2px,text-align:left
    classDef alertStyle fill:#fff3e0,stroke:#ff6f00,stroke-width:2px
    
    class T1,T2,T3 templateStyle
    class A1 alertStyle
```

## 💡 Quick Tips

### When to Use This Framework
- 📌 Receiving new assignments
- 📌 Interpreting ambiguous requests  
- 📌 Proposing significant changes
- 📌 Before taking irreversible actions
- 📌 When alignment is critical

### Common Pitfalls to Avoid
- ❌ Acting on assumptions without confirmation
- ❌ Hiding your reasoning or concerns
- ❌ Skipping steps when rushed
- ❌ Being vague about intended actions
- ❌ Forgetting to set timeout expectations

### Success Indicators
- ✅ Fewer misunderstandings and rework
- ✅ Increased trust from supervisors
- ✅ Clear audit trail of decisions
- ✅ Better alignment with goals
- ✅ Faster approvals through clarity

## 📝 Text Template for Copy/Paste

```
Subject: [Topic] - Seeking Confirmation on Approach

**What I Heard:**
"[Exact quote or request]"
Received from: [Name] on [Date/Time]

**What I Understand:**
Based on this request, I understand that you want me to [interpretation].

Key assumptions I'm making:
- [Assumption 1]
- [Assumption 2]

Questions/Ambiguities:
- [Any unclear points]

My confidence level: [High/Medium/Low]

**What I Intend to Do:**
1. [Specific action with timeline]
2. [Specific action with timeline]
3. [Specific action with timeline]

Expected completion: [Date]

**Why I Believe This Is Right:**
- Aligns with our goal of [specific goal]
- This approach will [benefit]
- I considered [alternative] but chose this because [reason]
- Main risk: [risk] which I'll mitigate by [mitigation]

**Seeking Confirmation:**
- Is my understanding correct?
- Should I proceed with this plan?
- Any adjustments needed?

If I don't hear back by [date/time], I will [fallback action].

Thank you,
[Your name]
```

## 🎓 Training Scenarios

Practice with these examples:

1. **Clear Request**: "Update the customer database by Friday"
2. **Ambiguous Request**: "Make the system better"
3. **Conflicting Request**: "Speed up delivery but add more testing"
4. **Emergency Request**: "Fix this ASAP!"

For each scenario, walk through all 5 steps of the framework.

---

*Remember: Clear communication prevents problems. When in doubt, spell it out!* 