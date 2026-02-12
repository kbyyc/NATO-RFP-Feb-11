# Module 1: Requirements Extraction

> Pattern: Single LLM Call (⭐)
> Agent: business-analyst
> Duration: ~15 minutes
> Inputs: RFP analysis documents
> Outputs: Structured requirements in YAML format

## Module Purpose

Extract all RFP requirements, evaluation criteria, and success factors into structured format for systematic evaluation.

## Execution Command

```bash
Task subagent_type=business-analyst description="Extract RFP requirements for cybersecurity component" prompt="Extract comprehensive requirements for the cybersecurity subcontractor component of City of Camrose SCADA Master Plan RFP #2025-36.

Input Documents:
- .claude/rfp/requirements-analysis.md (comprehensive RFP breakdown)
- .claude/rfp/cybersecurity-requirements-matrix.md (cybersecurity-specific)
- .claude/evaluation/config/evaluation-criteria.yaml (structure template)

Create structured outputs:

1. outputs/requirements/requirements-matrix.yaml:
   Complete requirements with:
   - Unique IDs (REQ-CYB-001 format)
   - RFP line number citations
   - Requirement description
   - Evidence needed
   - Criticality (mandatory/high/medium/low)
   - Deliverable mapping

2. outputs/requirements/evaluation-weights.yaml:
   100-point distribution:
   - Company Profile: 30 points
   - Understanding Scope: 10 points
   - Methodology: 30 points (HIGHEST)
   - Schedule: 10 points
   - Pricing: 20 points

3. outputs/requirements/success-criteria.yaml:
   Define what constitutes success for each category

Focus on cybersecurity-specific requirements:
- ISA/IEC 62443 compliance (RFP Line 242)
- Cybersecurity Strategy Document deliverable
- Network segmentation and security architecture
- Risk assessment and compliance roadmap
- Bill C-8 federal compliance readiness

Save outputs to .claude/evaluation/outputs/requirements/ directory."
```

## Expected Outputs

### File 1: requirements-matrix.yaml

```yaml
requirements:
  REQ-CYB-001:
    category: "mandatory_deliverable"
    description: "Cybersecurity Strategy Document"
    rfp_section: "4.5 Final Deliverables - Item #5"
    rfp_line: 225
    evidence_needed:
      - "Complete standalone document"
      - "ISA/IEC 62443 compliance framework"
      - "Risk assessment and roadmap"
    criticality: "mandatory"
    our_deliverable: "cybersecurity_strategy_document"

  REQ-CYB-002:
    category: "primary_objective"
    description: "Define cybersecurity strategies compliant with ISA/IEC 62443"
    rfp_section: "5.1 Primary Objectives - Objective #3"
    rfp_line: 242
    evidence_needed:
      - "ISA/IEC 62443 framework implementation"
      - "Zone/conduit model"
      - "Security level determination"
    criticality: "high"
    our_deliverable: "compliance_roadmap"

  # ... (continue for all requirements)
```

### File 2: evaluation-weights.yaml

```yaml
total_points: 100

categories:
  company_profile:
    points: 30
    weight_percent: 30
    focus_areas:
      - company_description_and_suitability
      - cybersecurity_expertise_demonstration
      - team_qualifications_and_roles
      - three_client_references

  understanding_scope:
    points: 10
    weight_percent: 10
    focus_areas:
      - regulatory_context_comprehension
      - cybersecurity_drivers_understanding
      - deliverables_clarity

  methodology:
    points: 30
    weight_percent: 30
    priority: "HIGHEST"
    focus_areas:
      - isa_iec_62443_implementation_approach
      - bill_c8_compliance_preparation
      - risk_based_prioritization
      - innovative_concepts_beyond_compliance

  schedule:
    points: 10
    weight_percent: 10
    focus_areas:
      - realistic_timeline_to_dec_31_2025
      - five_key_milestones
      - integration_with_lead_timeline

  pricing:
    points: 20
    weight_percent: 20
    formula: "(lowest_price / our_price) × 20"
    target_range: "$100K-$180K"
```

### File 3: success-criteria.yaml

```yaml
category_targets:
  company_profile:
    minimum_acceptable: 21  # 70% of 30 points
    target_goal: 24         # 80% of 30 points
    excellence: 27          # 90% of 30 points

  methodology:
    minimum_acceptable: 21  # 70% of 30 points
    target_goal: 27         # 90% of 30 points (HIGHEST PRIORITY)
    excellence: 30          # 100% of 30 points

  # ... (for each category)

overall_targets:
  minimum_competitive: 70   # 70/100 points
  target_goal: 80          # 80/100 points
  excellence: 90           # 90/100 points

evidence_quality_targets:
  strong_evidence_minimum: 80  # 80% of claims have Strong/Adequate evidence
  weak_evidence_maximum: 20    # <20% Weak evidence
  missing_evidence_maximum: 0  # 0% Missing for critical claims

competitive_positioning_targets:
  differentiators_minimum: 2   # At least 2 clear differentiators
  strengths_minimum: 5         # At least 5 competitive strengths
  gaps_maximum: 2              # Maximum 2 competitive gaps (with mitigation)
```

## Quality Gate

### Phase 1 Success Criteria

- [x] All mandatory requirements identified (from RFP Section C)
- [x] All evaluation criteria mapped (100 points distributed)
- [x] All cybersecurity-specific requirements extracted
- [x] Success criteria defined for each category
- [x] Output files created in YAML format

### Proceed to Phase 2 If

- All output files exist and validate
- Requirements matrix complete and traceable to RFP
- Evaluation weights match RFP (30/10/30/10/20)
- No critical requirements missing

---

*Module 1 extracts and structures all RFP requirements enabling systematic evaluation in subsequent phases.*
