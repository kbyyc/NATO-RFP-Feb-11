---
document_type: "document"
authority_level: "operational"
version: "1.0.0"
last_updated: "2026-01-05"
created_by: "backfill-script"
status: "active"
title: ""What I Intend to Do" Framework - Visual Poster"
keywords: ["wiitd-framework-poster"]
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
# "What I Intend to Do" Framework - Visual Poster

## The 5-Step Communication Framework for Clear Decision Making

```mermaid
flowchart TB
    %% Title Section
    subgraph title["🎯 WHAT I INTEND TO DO (WIITD) FRAMEWORK"]
        subtitle["Clear Communication → Aligned Action → Better Outcomes"]
    end
    
    %% Main Process Flow
    subgraph main["📋 The 5-Step Process"]
        direction TB
        
        Step1["📝 <b>1. WHAT I HEARD</b><br/>━━━━━━━━━━━━━━━<br/>✓ Capture exact words<br/>✓ Note source & context<br/>✓ Record timestamp<br/>✓ No interpretation yet"]
        
        Step2["🧠 <b>2. WHAT I UNDERSTAND</b><br/>━━━━━━━━━━━━━━━<br/>✓ State your interpretation<br/>✓ List all assumptions<br/>✓ Flag any ambiguities<br/>✓ Rate confidence (H/M/L)"]
        
        Step3["📋 <b>3. WHAT I INTEND TO DO</b><br/>━━━━━━━━━━━━━━━<br/>✓ List specific actions<br/>✓ Define clear timeline<br/>✓ Identify resources<br/>✓ Set measurable outcomes"]
        
        Step4["✅ <b>4. WHY THIS IS RIGHT</b><br/>━━━━━━━━━━━━━━━<br/>✓ Show goal alignment<br/>✓ Explain your rationale<br/>✓ Note alternatives considered<br/>✓ Assess risks & benefits"]
        
        Step5["❓ <b>5. SEEKING CONFIRMATION</b><br/>━━━━━━━━━━━━━━━<br/>✓ Ask: 'Is this correct?'<br/>✓ Request any clarification<br/>✓ Set response timeout<br/>✓ Define fallback plan"]
        
        Step1 --> Step2 --> Step3 --> Step4 --> Step5
    end
    
    %% Decision Point
    Step5 --> Decision{Response?}
    Decision -->|"✅ Approved"| Execute["🚀 EXECUTE<br/>Document outcome"]
    Decision -->|"🔄 Changes"| Step2
    Decision -->|"⏱️ Timeout"| Fallback["Apply fallback<br/>strategy"]
    
    %% Best Practices
    subgraph practices["💡 Best Practices"]
        direction LR
        DO["✅ <b>DO</b><br/>• Be specific<br/>• Show reasoning<br/>• Wait for reply<br/>• Document all"]
        DONT["❌ <b>DON'T</b><br/>• Assume intent<br/>• Hide concerns<br/>• Act alone<br/>• Skip steps"]
    end
    
    %% When to Use
    subgraph when["📍 When to Use"]
        W1["New assignments"]
        W2["Unclear requests"]
        W3["Major decisions"]
        W4["Before big actions"]
        W1 ~~~ W2 ~~~ W3 ~~~ W4
    end
    
    %% Styling
    classDef processStyle fill:#e3f2fd,stroke:#1976d2,stroke-width:3px,color:#000
    classDef decisionStyle fill:#fff3e0,stroke:#f57c00,stroke-width:3px,color:#000
    classDef practiceStyle fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px,color:#000
    classDef whenStyle fill:#e8f5e9,stroke:#388e3c,stroke-width:2px,color:#000
    
    class Step1,Step2,Step3,Step4,Step5 processStyle
    class Decision,Execute,Fallback decisionStyle
    class DO,DONT practiceStyle
    class W1,W2,W3,W4 whenStyle
```

## Quick Reference Card

```mermaid
flowchart LR
    subgraph card["🎴 WIITD Quick Reference Card"]
        direction TB
        
        subgraph template["📝 Email/Message Template"]
            T["<b>Subject:</b> [Topic] - Seeking Confirmation<br/><br/><b>1. What I Heard:</b><br/>'[exact words]' from [who] at [when]<br/><br/><b>2. What I Understand:</b><br/>You want me to [interpretation]<br/>Assuming: [list]<br/>Questions: [any?]<br/><br/><b>3. What I Intend to Do:</b><br/>• [Action 1 by date]<br/>• [Action 2 by date]<br/><br/><b>4. Why This Is Right:</b><br/>Aligns with [goal] because [reason]<br/><br/><b>5. Confirmation:</b><br/>Is this correct? Any changes?<br/>Will proceed by [date/time] if no response."]
        end
        
        subgraph signals["⚠️ Warning Signals"]
            S["• Vague requests<br/>• Multiple interpretations<br/>• Goal conflicts<br/>• High risk/impact<br/>• Irreversible actions"]
        end
        
        subgraph success["✨ Success Metrics"]
            M["• Fewer reworks<br/>• Faster approvals<br/>• Clear audit trails<br/>• Better alignment<br/>• Increased trust"]
        end
    end
    
    classDef cardStyle fill:#fffde7,stroke:#f9a825,stroke-width:2px,text-align:left
    class T,S,M cardStyle
```

## Remember: When in doubt, spell it out! 🎯 