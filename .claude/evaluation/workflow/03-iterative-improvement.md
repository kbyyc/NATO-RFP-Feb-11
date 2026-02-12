# Iterative Improvement Workflow

> Pattern: **User-in-the-Loop Refinement**
> Purpose: Process each improvement recommendation with clarifying questions and user approval
> Input: `.claude/evaluation/outputs/gaps/improvement-plan.md`
> Last Updated: Current

## Workflow Overview

This workflow processes each improvement recommendation iteratively:
1.  **Analyze**: Run `modules/05-gap-analyzer.md` to identify improvements.
2.  **Present**: Show recommendation with context.
3.  **Clarify**: Ask clarifying questions.
4.  **Propose**: Suggest specific text changes.
5.  **Approve**: Wait for user approval.
6.  **Execute**: Implement the approved change.
7.  **Verify**: Re-run `modules/04-scoring-calculator.md` to see score impact.

## Improvement Queue (Priority Order)

Review `outputs/gaps/improvement_opportunities.yaml` to prioritize:

### Priority levels
1.  **Critical (Must Complete)**: Mandatory requirements missing (Disqualification risk).
2.  **High (Significant Impact)**: High-weighted sections with low scores.
3.  **Medium (Quality Enhancements)**: Good sections that could be Great.
4.  **Quick Wins**: Easy fixes with visible impact.

## Iterative Processing Template

### For Each Recommendation

**Step 1: Present Recommendation**
Display title, priority, impact, time required, current state, and the gap/issue.

**Step 2: Ask Clarifying Questions**
Ask 1-3 specific questions about approach, constraints, or preferences.

**Step 3: Present Proposed Changes**
Show the file path, section, exact proposed text addition/edit, and rationale.
*Ask: Approve to proceed? (yes/modify/skip)*

**Step 4: Execute Upon Approval**
Make the edit and confirm completion.

## User Control Points

### At Any Time You Can
- **Pause**: Stop and review progress.
- **Skip**: Move to next recommendation without implementing.
- **Modify**: Adjust proposed changes before executing.
- **Prioritize**: Reorder remaining improvements.
- **Complete**: End workflow if satisfied with current state.

### Quality Gates
- **After each improvement**: Verify change made, confirm impact, check for side effects.
- **After Critical items**: Reassess submission readiness.
