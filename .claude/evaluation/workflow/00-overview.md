# RFP Evaluation Workflow Overview

> Pattern: **Evaluator-Optimizer** (⭐⭐⭐⭐)
> Purpose: Systematic assessment of proposal against RFP requirements
> Framework Alignment: @.context/standards/tech-stack/ai/agents/AI_Agent_Evaluation_Framework.md
> Last Updated: Current

## Pattern Selection Rationale

### Why Evaluator-Optimizer Pattern

**Task Characteristics**:
- ✅ **Iterative refinement needed**: Proposal sections require quality validation and improvement.
- ✅ **Clear evaluation criteria**: RFPs provided explicit scoring frameworks.
- ✅ **Quality over speed**: Submission quality is more important than completion speed.
- ✅ **Multiple refinement cycles**: Content improvement through systematic review.

**Pattern Score**: 4.2/5.0 (Excellent fit)

| Criteria | Weight | Score | Justification |
|----------|--------|-------|---------------|
| Task Complexity Match | 30% | 5/5 | Perfect fit - iterative quality improvement |
| Performance Requirements | 25% | 4/5 | Quality critical, timeline usually allows depth |
| Decomposability | 20% | 4/5 | Natural evaluation phases (extract, assess, optimize, validate) |
| Error Tolerance | 15% | 4/5 | Can iterate on issues, not brittle |
| Maintenance Burden | 10% | 4/5 | Reusable for future RFPs |

## Workflow Architecture

### Modular Component Structure

```
.claude/evaluation/
├── workflow/              # Workflow orchestration files
│   ├── 00-overview.md    # This file - pattern and architecture
│   ├── 01-setup.md       # Initial setup and configuration
│   ├── 03-iterative-improvement.md # Guide for refining content
│   └── 04-package-assembly.md      # Guide for final package creation
├── modules/              # Reusable evaluation modules
│   ├── 01-requirements-extractor.md
│   ├── 02-content-evaluator.md
│   ├── 03-evidence-validator.md
│   ├── 04-scoring-calculator.md
│   ├── 05-gap-analyzer.md
│   └── 06-readiness-assessor.md
├── outputs/              # Evaluation results (gitignored)
│   ├── requirements/     # Extracted RFP requirements
│   ├── assessments/      # Section-by-section evaluations
│   ├── scoring/          # Scoring matrices and calculations
│   ├── gaps/             # Gap analysis and improvements
│   └── readiness/        # Final readiness assessment
└── config/               # Configuration files
    ├── evaluation-criteria.yaml
    └── scoring-rubrics.yaml
```

### Why Modular Design

**Advantages**:
- ✅ **Token efficiency**: Each module <2000 tokens, avoiding output limits.
- ✅ **Reusability**: Modules applicable to any RFP.
- ✅ **Maintainability**: Clear separation of concerns.
- ✅ **Parallel execution**: Independent modules can run concurrently.
- ✅ **Quality gates**: Clear checkpoints between phases.
- ✅ **Incremental progress**: Complete modules persist even if workflow interrupted.

**Framework Alignment**:
- Follows AI Agent Evaluation Framework modular principles.
- Implements clear abstraction layers (single responsibility).
- Enables progressive enhancement (start simple, add complexity).
- Supports transparency principle (each module traceable).

## Evaluation Phases

### Phase 1: Requirements Extraction
**Module**: `modules/01-requirements-extractor.md`
**Pattern**: Single LLM call per RFP section.
**Output**: Structured YAML with all requirements, criteria, and success factors.
**Agent**: `business-analyst`

### Phase 2: Content Evaluation
**Module**: `modules/02-content-evaluator.md`
**Pattern**: Routing to specialized evaluators.
**Output**: Section-specific assessments with preliminary scoring.
**Agents**: `business-analyst`, `architect`, `qa-engineer`

### Phase 3: Evidence Validation
**Module**: `modules/03-evidence-validator.md`
**Pattern**: Single LLM call with validation rules.
**Output**: Evidence quality matrix and verification status.
**Agent**: `qa-engineer`

### Phase 4: Scoring Calculation
**Module**: `modules/04-scoring-calculator.md`
**Pattern**: Deterministic calculation.
**Output**: Final scores per RFP formula and competitive positioning.
**Agent**: `product-manager`

### Phase 5: Gap Analysis
**Module**: `modules/05-gap-analyzer.md`
**Pattern**: Single LLM call with improvement focus.
**Output**: Identified gaps, prioritized improvement recommendations.
**Agent**: `tech-debt-analyzer`

### Phase 6: Readiness Assessment
**Module**: `modules/06-readiness-assessor.md`
**Pattern**: Single LLM call with decision framework.
**Output**: Go/no-go recommendation and risk assessment.
**Agent**: `strategic-planner`

## Success Metrics

### Evaluation Quality Gates

**Requirements Coverage**:
- ✅ All mandatory requirements identified and mapped.
- ✅ All evaluation points addressed.
- ✅ All RFP citations traceable.

**Content Quality**:
- ✅ All sections scored against rubric.
- ✅ Evidence validated for all claims.
- ✅ Language alignment verified.
- ✅ Coherency across sections confirmed.
- ✅ Competitive positioning clear.

## Framework Compliance Checklist

**✅ Simplicity Principle**:
- [x] Started with simplest pattern that works (Evaluator-Optimizer).
- [x] Minimal viable complexity (6 sequential modules).
- [x] Clear abstraction layers (one responsibility per module).

**✅ Transparency Principle**:
- [x] Visible evaluation process (module outputs show decisions).
- [x] Step documentation (each module creates traceable output).
- [x] Error visibility (validation flags issues clearly).
