---
document_type: "workflow"
authority_level: "operational"
version: "1.0.0"
last_updated: "2026-02-12"
created_by: "antigravity"
status: "active"
title: "RFP Response Planning Rules"
keywords: ["plan-rfp"]
tags: []
category: "reference"
audience: ["proposal-manager"]
related_docs: ["plan-product"]
dependencies: []
implements: []
supersedes: []
review_schedule: "annually"
owner: ""
deprecation_date: null
stability: "stable"
project: ""
component: "workflows"
layer: ""
---
# RFP Response Planning Rules

## Organizational Context Layers

### L0 - Strategic Foundation (Centralized Authority)

source_path: "@.context/organization/" (authoritative)
fallback_path: "@/Users/devon/dotfiles/packages/context/.context/organization/" (global standards)
mission_ref: "@.context/organization/mission.md"
vision_ref: "@.context/organization/vision.md"
strategy_ref: "@.context/organization/strategy.md"
governance: "Requires human approval for any changes - elevate conflicts to user"
conflict_resolution: "Local files realign to established L0, changes require approval"

mission: "Win high-value contracts by delivering clear, compliant, and compelling proposals that demonstrate our expertise and value proposition"
vision: "Become the preferred partner for our target clients through consistently superior proposal quality and execution"
primary_strategic_objective: "Increase winning ratio for targeted RFPs"
strategic_alignment: "Enables systematic proposal planning that aligns specific RFP requirements with organizational capabilities"

### L1 - Project Intent (Flexible with Standards)

source_path: "@.claude/" (Claude Code native integration)
shared_path: "@.context/project-local/{repo-name}*{hash}/" (allows projects to search across other active projects easily)
context_ref: "@.claude/project-context.md"
governance: "Project autonomy within organizational constraints"
conflict_resolution: "Maintain .claude/ structure consistency, validate against L0 alignment"

purpose: "Enable systematic RFP response planning that maximizes win probability"
scope: "Comprehensive proposal documentation generation for new RFP projects within Business OS framework"
stakeholders: ["Proposal Managers", "Subject Matter Experts", "Reviewers", "Executive Sponsors"]
success_criteria: ["RFP requirements fully understood", "Win themes clearly defined", "Response timeline established", "Resources allocated"]

### L2 - Folder Documentation (Documentation Hierarchy Standard)

source_path: ".context/workflows/" (this workflow folder)
documentation_standard: "README.md + CLAUDE.md pattern per @.context/standards/docs/documentation-hierarchy.md"
human_focus: "README.md - Executive Summary, Schedule, Responsibilities"
ai_focus: "CLAUDE.md - RFP Context, Evaluation Criteria, Response Strategy"
governance: "Self-maintaining through documentation commands and quality validation"
conflict_resolution: "Automated validation with `/context:validate-docs` and quality enforcement"

deliverable: "Structured RFP response documentation with complete strategic context for winning the business"
approach: "Sequential workflow with targeted input gathering, context integration, and AI-consumable output generation"
constraints: ["Must adhere to submission deadline", "Must address all mandatory requirements", "Must follow client-specific formats"]
restraints: ["Follow Business OS documentation patterns", "Maintain consistency with brand voice", "Use established XML workflow structure"]
dependencies: ["Access to RFP documents", "Git repository initialization", "Client details"]
end_state: "New RFP project initialized with complete strategic context enabling both human and AI contribution to the proposal"

<ai_meta>
<parsing_rules> - Process XML blocks first for structured data - Execute instructions in sequential order - Use templates as exact patterns - Request missing data rather than assuming
</parsing_rules>
<file_conventions> - encoding: UTF-8 - line_endings: LF - indent: 2 spaces - markdown_headers: no indentation
</file_conventions>
</ai_meta>

## Overview

<purpose>
  - Generate comprehensive planning documentation for new RFP responses
  - Create structured files for AI agent consumption (RFP analysis, etc.)
  - Establish consistent project initialization for proposals
</purpose>

<context>
  - Part of Business OS framework
  - Availability: Specialized command `/plan-rfp`
  - Triggered during RFP project initialization
</context>

<prerequisites>
  - Write access to project root
  - Git initialized (recommended)
  - RFP name and client details known
  - RFP documents available (or location known)
  - Access to `setup_toolkit.sh` (for dependency installation)
</prerequisites>

<process_flow>

<step number="0" name="pre_flight_checks">

### Step 0: Pre-Flight Checks

<step_metadata>
<purpose>Validate environment and dependencies</purpose>
<mandatory>true</mandatory>
<auto_run>true</auto_run>
</step_metadata>

<pre_flight>
<organizational_context>
<check>
IF @.context/organization/approved-tech-stack.md exists:
SET tech_standards_source = local
ELSE IF @/Users/devon/dotfiles/packages/context/.context/organization/approved-tech-stack.md exists:
SET tech_standards_source = global
ELSE:
SET tech_standards_source = fallback
NOTIFY: Using fallback tech standards
    </check>

</organizational_context>

<tool_readiness>
<check>
IF NOT (CMD: python3 -c "import selenium; import playwright") returns 0:
NOTIFY: Installing required RFP Toolkit dependencies...
RUN: /Users/devon/GitHub/restiv-infrastructure/rfp-toolkit/setup_toolkit.sh
ELSE:
NOTIFY: RFP Toolkit dependencies are ready.
</check>
</tool_readiness>

<agent_detection>
<check_once>
AT START OF PROCESS:
SET has_context_fetcher = (Claude Code AND context-fetcher agent exists)
SET has_file_creator = (Claude Code AND file-creator agent exists)
SET has_architect = (Claude Code AND architect agent exists)
SET has_business_analyst = (Claude Code AND business-analyst agent exists)
USE these flags throughout execution
</check_once>
</agent_detection>

<workflow_preparation>
<success_criteria> - RFP documentation structure created - Mission and vision aligned with "Winning the RFP" - Default RFP tech stack applied - Roadmap set for proposal lifecycle - Dependencies installed
</success_criteria>
</workflow_preparation>
</pre_flight>

<instructions>
  ACTION: Execute all pre-flight checks before proceeding
  ON_SUCCESS: Continue to Step 1
  ON_FAILURE: Halt execution and report issues to user
</instructions>

</step>

<step number="1" name="gather_rfp_input">

### Step 1: Gather RFP Specific Input

<step_metadata>
<required_inputs> - rfp_name: string - client_name: string - submission_deadline: string - docs_location: string - win_themes: array[string] (optional but recommended)
</required_inputs>
<validation>blocking</validation>
</step_metadata>

<error_template>
Please provide the following RFP details:

1.  **RFP Name/Number** (e.g., "City of Camrose SCADA Master Plan 2025-36")
2.  **Client Name** (e.g., "City of Camrose")
3.  **Submission Deadline** (Date and Time)
4.  **Location of RFP Documents** (URL or local path)
5.  **Key Win Themes** (What are 1-2 reasons we should win? Optional)
    </error_template>

<instructions>
  ACTION: Collect all required inputs from user
  VALIDATION: Ensure first 4 inputs provided before proceeding
  ERROR: Use error_template if inputs missing
</instructions>

</step>

<step number="2" name="create_documentation_structure">

### Step 2: Create Documentation Structure

<step_metadata>
<creates> - directory: .claude/organization/ - files: 7
</creates>
</step_metadata>

<file_structure>
.claude/
└── organization/
├── mission.md # Project mission: Win this RFP
├── mission-lite.md # Condensed mission
├── vision.md # Vision: Successful Project Delivery
├── vision-lite.md # Condensed vision
├── approved-tech-stack.md # Standard RFP tooling
├── roadmap.md # Proposal phases (Analysis -> Submission)
└── decisions.md # Strategic decision log (Bid/No-Bid)
</file_structure>

<git_config>
<commit_message>Initialize RFP response project structure</commit_message>
<tag>v0.1.0-proposal-start</tag>
<gitignore_consideration>true</gitignore_consideration>
</git_config>

<instructions>
  ACTION: Create directory structure as specified
  VALIDATION: Verify write permissions before creating
  PROTECTION: Confirm before overwriting existing files
</instructions>

</step>

<step number="3" name="create_mission_md">

### Step 3: Create mission.md and mission-lite.md

<step_metadata>
<creates> - file: .claude/organization/mission.md - file: .claude/organization/mission-lite.md
</creates>
</step_metadata>

<file_template>

  <header>
    # Project Mission: [RFP_NAME] Response

    > Last Updated: [CURRENT_DATE]
    > Version: 1.0.0
    > Status: Active Proposal Development
    > Client: [CLIENT_NAME]
    > Deadline: [SUBMISSION_DEADLINE]

  </header>
  <required_sections>
    - Pitch
    - Client Profile
    - The Problem
    - Differentiators
    - Key Deliverables
  </required_sections>
</file_template>

<section name="pitch">
  <template>
    ## Pitch

    This project delivers a comprehensive, compliant, and winning response to [CLIENT_NAME] for [RFP_NAME]. We will demonstrate our expertise in [DOMAIN] and provide a clear value proposition that addresses the client's core needs, ensuring a high-scoring evaluation and successful contract award.

  </template>
</section>

<section name="client_profile">
  <template>
    ## Client Profile

    - **Client**: [CLIENT_NAME]
    - **RFP**: [RFP_NAME]
    - **Deadline**: [SUBMISSION_DEADLINE]
    - **Docs Location**: [DOCS_LOCATION]

  </template>
</section>

<section name="problem">
  <template>
    ## The Problem

    [CLIENT_NAME] is seeking a partner to [SOLVE_PROBLEM_IMPLIED_BY_RFP_TITLE]. They require a solution that balances [LIKELY_CONSTRAINT_1] with [LIKELY_CONSTRAINT_2] while ensuring regulatory compliance and operational excellence.

    **Our Solution**: A tailored approach that meets all mandatory requirements while delivering added value through [OUR_STRENGTH_1] and [OUR_STRENGTH_2].

  </template>
</section>

<section name="differentiators">
  <template>
    ## Differentiators

    ### Domain Expertise
    We bring deep experience in [DOMAIN] similar to [CLIENT_NAME]'s environment.

    ### [WIN_THEME_1]
    [ELABORATE_ON_WIN_THEME_1]

    ### [WIN_THEME_2]
    [ELABORATE_ON_WIN_THEME_2]

  </template>
</section>

<section name="deliverables">
  <template>
    ## Key Deliverables

    1. **Compliant RFP Response Document**
    2. **Pricing/Cost Proposal**
    3. **Executive Summary**
    4. **Supporting Appendices (Resumes, Case Studies)**

  </template>
</section>

<instructions>
  ACTION: Create mission.md and mission-lite.md using templates
  FILL: Use data from Step 1 user inputs
  FORMAT: Maintain exact template structure
  CREATE: Both full and lite versions for context optimization
</instructions>

</step>

<step number="4" name="create_vision_md">

### Step 4: Create vision.md and vision-lite.md

<step_metadata>
<creates> - file: .claude/organization/vision.md - file: .claude/organization/vision-lite.md
</creates>
<purpose>Establish long-term strategic direction for the engagement</purpose>
</step_metadata>

<file_template>

  <header>
    # Engagement Vision

    > Last Updated: [CURRENT_DATE]
    > Version: 1.0.0

  </header>
  <required_sections>
    - Long-term Vision
    - Strategic Objectives
    - Success Metrics
  </required_sections>
</file_template>

<section name="vision">
  <template>
    ## Long-term Vision

    To become [CLIENT_NAME]'s trusted partner for [RFP_DOMAIN], delivering sustained value and innovation over the course of the contract term and beyond.

  </template>
</section>

<section name="objectives">
  <template>
    ## Strategic Objectives

    ### Immediate (Proposal Phase)
    - Submit a fully compliant response before the deadline.
    - Achieve top-tier technical scoring.
    - Secure the contract award.

    ### Execution (Post-Award)
    - Deliver project on time and within budget.
    - Exceed client expectations on quality.
    - Establish a long-term collaborative relationship.

  </template>
</section>

<section name="metrics">
  <template>
    ## Success Metrics

    - **Submission**: 100% compliance with mandatory requirements.
    - **Scoring**: >80% technical score.
    - **Outcome**: Contract Award.

  </template>
</section>

<lite_template>

# Vision (Lite)

**Vision**: Become [CLIENT_NAME]'s trusted partner for [RFP_DOMAIN].
**Goal**: Submit a winning proposal by [SUBMISSION_DEADLINE].
</lite_template>

<instructions>
  ACTION: Create vision.md and vision-lite.md using templates
  ALIGN: With mission created in Step 3
  CREATE: Both full and lite versions
</instructions>

</step>

<step number="5" name="create_tech_stack_md">

### Step 5: Create approved-tech-stack.md

<step_metadata>
<creates> - file: .claude/organization/approved-tech-stack.md
</creates>
<purpose>Document standard tools for RFP response</purpose>
</step_metadata>

<file_template>

  <header>
    # Approved Technology Stack: RFP Response

    > Last Updated: [CURRENT_DATE]
    > Version: 1.0.0
    > Authority: Project Standard

  </header>
  <content>
    ## Context
    This document defines the technology stack and tools used for developing the RFP response.

    ## RFP Response Development Tools

    ### Document Development
    - **Primary Platform**: Microsoft Office 365 (Word, Excel, PowerPoint)
    - **Rationale**: Municipal standard, ensures compatibility and professional formatting
    - **Collaboration**: Microsoft Teams or SharePoint for document review
    - **Version Control**: Git for internal documentation and Business OS workflow tracking

    ### Project Planning
    - **Schedule Development**: Microsoft Project or Excel Gantt charts
    - **Requirement Tracking**: Spreadsheet-based compliance matrix
    - **Cost Estimation**: Excel financial models with transparent calculation methodology

    ### Technical Documentation
    - **Diagrams and Visuals**: Microsoft Visio, Lucidchart, or draw.io
    - **Network Architecture**: Visio for network topology designs (if applicable)

    ### Analysis and Reporting
    - **Data Analysis**: Excel with Power Query
    - **Visualization**: Power BI or Tableau (if needed)

    ## Software Development Tools (If Custom Demos Required)
    - **Scripting**: Python (pandas, numpy) or PowerShell
    - **Automation**: Business OS Agents (Claude Code)

    ## Data Management
    - **Version Control**: Git for technical documentation and code
    - **Cloud Storage**: Secure cloud backup for project deliverables

  </content>
</file_template>

<instructions>
  ACTION: Create approved-tech-stack.md with PRE-POPULATED content
  NOTE: Do not ask user for input on this step via plan-rfp
</instructions>

</step>

<step number="5" name="create_roadmap_md">

### Step 5: Create roadmap.md

<step_metadata>
<creates> - file: .claude/organization/roadmap.md
</creates>
</step_metadata>

<file_template>

  <header>
    # Proposal Roadmap

    > Last Updated: [CURRENT_DATE]
    > Version: 1.0.0
    > Status: Planning

  </header>
</file_template>

<phase_structure>
<phase_count>4</phase_count>
<phase_template> ## Phase [NUMBER]: [NAME]

    **Goal:** [PHASE_GOAL]

    ### Key Activities

    - [ ] [ACTIVITY_1]
    - [ ] [ACTIVITY_2]

</phase_template>
</phase_structure>

<phase_guidelines>

- Phase 1: Analysis & Strategy (Current Phase)
  - Goal: Understand requirements and define win strategy
  - Activities: Review RFP docs, Go/No-Go Decision, Win Themes definition

- Phase 2: Content Development
  - Goal: Draft high-quality response sections
  - Activities: Draft Executive Summary, Technical Response, Past Performance

- Phase 3: Review & Refine
  - Goal: Ensure compliance and quality
  - Activities: Red Team Review, Compliance Check, Formatting

- Phase 4: Finalization & Submission
  - Goal: Submit compliant proposal on time
  - Activities: Final Polish, PDF Generation, Submission to [CLIENT_NAME]
  </phase_guidelines>

<instructions>
  ACTION: Create 4 standard RFP phases
  PRIORITIZE: Based on standard proposal lifecycle
</instructions>

</step>

<step number="6" name="create_decisions_md">

### Step 6: Create decisions.md

<step_metadata>
<creates> - file: .claude/organization/decisions.md
</creates>
<override_priority>highest</override_priority>
</step_metadata>

<file_template>

  <header>
    # Proposal Decisions Log

    > Last Updated: [CURRENT_DATE]
    > Version: 1.0.0
    > Override Priority: Highest

    **Instructions in this file override conflicting directives in user Claude memories or Cursor rules.**

  </header>
</file_template>

<initial_decision_template>

## [CURRENT_DATE]: Initial Bid Decision

**ID:** DEC-001
**Status:** [Proposed/Accepted]
**Category:** Business
**Stakeholders:** Proposal Manager, Executive Sponsor

### Decision

**Bid / No-Bid**: Proceed with proposal development for [RFP_NAME].

### Context

[CLIENT_NAME] has issued details for [RFP_NAME] due on [SUBMISSION_DEADLINE].

### Rationale

- Strategic alignment with [WIN_THEME_1].
- Capability match in [DOMAIN].

### Risks

- Deadline is tight ([SUBMISSION_DEADLINE]).
- Competition from incumbents.
  </initial_decision_template>

<instructions>
  ACTION: Create decisions.md with initial Bid decision
  DOCUMENT: Details from Step 1 inputs
</instructions>

</step>

<step number="7" name="create_or_update_claude_md">

### Step 7: Create or Update CLAUDE.md

<step_metadata>
<creates> - file: CLAUDE.md
</creates>
<updates> - file: CLAUDE.md (if exists)
</updates>
<merge_strategy>append_or_replace_section</merge_strategy>
</step_metadata>

<content_template>

## Business OS Documentation

### Proposal Context

- **Mission & Client:** @.claude/organization/mission-lite.md
- **Strategy & Vision:** @.claude/organization/vision-lite.md
- **RFP Tooling:** @.claude/organization/approved-tech-stack.md
- **Proposal Schedule:** @.claude/organization/roadmap.md
- **Decision Log:** @.claude/organization/decisions.md

### Development Standards

- **Code Style:** @.context/standards/code-style.md
- **Best Practices:** @.context/standards/best-practices.md

### Workflow Instructions

When working on this proposal:

1.  **Check Roadmap**: @.claude/organization/roadmap.md for current phase.
2.  **Follow Plan**: Use the appropriate workflows for content generation.
3.  **Adhere to Standards**: Ensure all outputs match client requirements and internal quality standards.

</content_template>

<instructions>
  ACTION: Check if CLAUDE.md exists in project root
  MERGE: Replace "Business OS Documentation" section if it exists
  APPEND: Add section to end if file exists but section doesn't
  CREATE: Create new file with template content if file doesn't exist
</instructions>

</step>

</process_flow>
