# Evaluation Workflow Setup

> Module: Setup and Configuration
> Pattern: Single LLM Call (⭐)
> Duration: ~5 minutes

## Purpose
Initialize evaluation workflow with configuration, directory structure, and baseline context for systematic RFP assessment.

## Setup Steps

### 1. Verify Directory Structure
**Action**: Confirm all evaluation directories exist.
```bash
ls -la .claude/evaluation/{workflow,modules,outputs,config}
```

### 2. Configure Criteria
**Action**: Customize `config/evaluation-criteria.yaml` for your specific RFP.
- Update `rfp_metadata` (Client, Number, Deadline).
- Update `evaluation_categories` (Weights, Descriptions).
- Update `mandatory_requirements`.

### 3. Verify Input Documents
**Action**: Ensure all proposal sections are drafted in `.claude/rfp-content/` or `.claude/proposal/`.

### 4. Execute Workflow
**Action**: Run the modules sequentially as described in `00-overview.md`.
