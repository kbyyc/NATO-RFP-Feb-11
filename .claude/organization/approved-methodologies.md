---
document_type: "document"
authority_level: "operational"
version: "1.0.0"
last_updated: "2026-01-05"
created_by: "backfill-script"
status: "active"
title: "Approved Methodologies"
keywords: ["approved-methodologies"]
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
# Approved Methodologies

> Last Updated: 2025-01-08
> Version: 1.1.0
> Status: Active

## Overview

This document defines the approved methodologies for software development, system modernization, and project execution within our organization. All methodologies must align with our architectural principles and business objectives.

## Enterprise Modernization Methodologies

### Open Source Replatforming Methodology (OSRM) ⭐ NEW
**Status**: Approved - Breakthrough Innovation
**Category**: Legacy System Modernization
**Complexity**: ⭐⭐⭐⭐ (Orchestrator-Workers Pattern)
**Legal Framework**: Clean-room methodology with complete team isolation

**Overview**: Revolutionary approach combining AI-powered legacy analysis with legal clean-room implementation practices to achieve 10x faster replatforming with zero license violation risk.

**Key Benefits**:
- **Speed**: 3-7 weeks vs traditional 6-12 months
- **Legal Safety**: Zero license contamination risk
- **Modern Architecture**: Cloudflare-native, edge-optimized design
- **Quality**: Comprehensive testing and validation framework

**When to Use**:
- Legacy system modernization projects
- License risk mitigation requirements
- Need for rapid modernization delivery
- Migration to cloud-native architectures

**Requirements**:
- Team isolation capabilities (separate analysis/implementation teams)
- AI agent coordination framework access
- Legal compliance framework understanding
- Modern architecture expertise (Cloudflare, serverless)

**Documentation**:
- **Research**: @.context/research/osrm-breakthrough-methodology.md
- **Workflow**: @.context/workflows/open-source-replatforming.md
- **Examples**: @.context/examples/osrm-patterns/

---

## Development Methodologies

### Agile Development
**Status**: Standard
**Category**: Software Development
**Applicability**: All development projects

**Framework**: Scrum/Kanban hybrid approach
**Sprint Duration**: 2 weeks
**Ceremonies**: Daily standup, sprint planning, retrospective, review

### Test-Driven Development (TDD)
**Status**: Required
**Category**: Code Quality
**Applicability**: All business logic implementation

**Requirements**:
- Tests written before implementation
- >90% code coverage for business logic
- Automated test execution in CI/CD pipeline

### Business OS Workflow Management
**Status**: Standard
**Category**: Project Management
**Applicability**: All projects using Business OS

**Components**:
- Product planning via `plan-product.md`
- Feature specification via `create-spec.md`
- Task execution via `execute-tasks.md`
- Multi-project orchestration via `orchestrate-integration.md`

---

## Architecture & Design Methodologies

### Standards-Driven Development
**Status**: Required
**Category**: Architecture
**Reference**: @.context/standards/standards-driven-development.md

**Framework**: 12 Architectural Principles Compliance
**Process**: Architecture checkpoint → Implementation → Validation
**Quality Gates**: All principles must be reviewed and documented

### API-First Design
**Status**: Standard
**Category**: System Integration
**Approach**: OpenAPI specification before implementation

### Event-Driven Architecture
**Status**: Preferred
**Category**: System Design
**Pattern**: Event choreography for cross-system integration

---

## Data Management Methodologies

### Schema-First Database Design
**Status**: Standard
**Category**: Data Architecture
**Reference**: @.context/standards/data/data-schema-standards.md

**Approach**: Reusable base schemas with application-specific extensions
**Benefits**: Consistency, reduced development time, maintainability

### Configuration-Driven Architecture
**Status**: Required
**Category**: System Configuration
**Reference**: @.context/standards/configuration-discovery.md

**Framework**: Environment-aware configuration without code changes
**Requirements**: All configuration centralized and validated

---

## Quality Assurance Methodologies

### AI-Driven Testing
**Status**: Standard
**Category**: Quality Assurance
**Reference**: @.context/standards/testing/ai-testing-standards.md

**Capabilities**: Test generation, self-healing tests, intelligent execution, predictive failure analysis
**Integration**: Augment manual testing with 85% coverage increase potential
**Frameworks**: CodeceptJS (9.2/10 organizational fit), Allure2 (8.5/10 organizational fit)
**ROI**: $245,000+ annual savings through automation and maintenance reduction

**Implementation Requirements**:
- AI-first test generation for new components
- Self-healing test maintenance with 80% confidence threshold
- Intelligent test execution with risk-based prioritization
- OpenTelemetry integration for comprehensive test telemetry
- Allure2 centralized reporting with AI insights integration

### Continuous Integration/Continuous Deployment
**Status**: Required
**Category**: Deployment
**Platform**: GitHub Actions (preferred)

**Pipeline Requirements**:
- Automated testing (unit, integration, e2e)
- Security scanning
- Performance benchmarking
- Automated deployment to staging
- Manual approval for production

---

## Integration & Coordination Methodologies

### Multi-Agent AI Coordination
**Status**: Standard
**Category**: AI Operations
**Reference**: @.context/standards/AI_Agent_Evaluation_Framework.md

**Pattern Selection Framework**:
- Start with simplest solution that could work
- Add complexity only when measurably beneficial
- Use orchestrator-workers for dynamic task decomposition
- Full agents only as last resort

### Cross-Project Integration Orchestration
**Status**: Standard
**Category**: System Integration
**Reference**: @.context/workflows/orchestrate-integration.md

**Approach**: Event-driven choreography with knowledge graph coordination
**Infrastructure**: Redis MCP coordination, Neo4j knowledge management

---

## Methodology Selection Guidelines

### Decision Framework
1. **Complexity Assessment**: Match methodology complexity to project needs
2. **Risk Evaluation**: Consider legal, technical, and business risks
3. **Resource Requirements**: Ensure team capabilities and tool availability
4. **Timeline Constraints**: Balance thoroughness with delivery requirements
5. **Quality Standards**: Maintain organizational quality benchmarks

### Escalation Process
- **Standard Application**: Team lead approval
- **Methodology Deviation**: Technical lead + product owner approval
- **New Methodology**: All stakeholders + legal review (if applicable)
- **Emergency Override**: Document justification, plan proper remediation

### Success Metrics
- **Delivery Velocity**: Time from concept to production
- **Quality Indicators**: Defect rates, performance benchmarks
- **Team Satisfaction**: Developer experience and productivity
- **Business Impact**: ROI, user satisfaction, competitive advantage

---

## Integration with Business OS

All approved methodologies must integrate with Business OS standards:

### Required Integrations
- **Documentation Standards**: Follow Business OS documentation patterns
- **Agent Coordination**: Compatible with AI agent frameworks
- **Quality Gates**: Implement organizational quality standards
- **Knowledge Management**: Contribute to organizational knowledge base

### Cross-References
- **Architectural Principles**: @.context/standards/architectural-principles.md
- **Best Practices**: @.context/standards/best-practices.md
- **Tech Stack Standards**: @.context/standards/tech-stack.md
- **Agent Evaluation**: @.context/standards/AI_Agent_Evaluation_Framework.md

---

## Methodology Lifecycle Management

### Review Schedule
- **Quarterly**: Methodology effectiveness review
- **Annual**: Comprehensive methodology audit and updates
- **Ad-hoc**: Emergency methodology changes or additions

### Innovation Pipeline
- **Research Phase**: Evaluate emerging methodologies
- **Pilot Phase**: Small-scale methodology validation
- **Adoption Phase**: Organization-wide rollout
- **Standardization**: Integration with Business OS

### Continuous Improvement
- Collect methodology success/failure metrics
- Gather team feedback and suggestions
- Monitor industry trends and innovations
- Regular methodology training and updates

---

**Next Actions**:
1. Roll out OSRM training to architecture and development teams
2. Create OSRM pilot program for suitable legacy modernization projects
3. Develop methodology assessment tools for project planning
4. Establish methodology success metrics and tracking systems