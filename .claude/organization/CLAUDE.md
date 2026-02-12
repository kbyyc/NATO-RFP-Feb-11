---
document_type: "document"
authority_level: "operational"
version: "1.0.0"
last_updated: "2026-01-05"
created_by: "backfill-script"
status: "active"
title: "Organizational Context Navigation (L0)"
keywords: ["CLAUDE"]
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
# Organizational Context Navigation (L0)

> Business OS Context Layer: Strategic Foundation
> Purpose: Workflow routing + organizational alignment + technology validation
> Context Load Target: <1,000 words
> Last Updated: 2025-08-13

## Purpose

This L0 organizational context provides strategic alignment validation and intelligent workflow routing for Business OS operations. Load only what's needed for navigation and decision-making at the organizational level.

## Workflow Routing Intelligence

### Intent-Based Workflow Selection
```yaml
# Smart routing based on user intent and project state

new_project_creation:
  triggers: ["create", "start", "new", "product", "project", "initialize"]
  workflow: "plan-product-lite.md"
  context_load: ["mission-lite.md", "approved-tech-stack.md"]
  escalation: "plan-product.md if detailed templates needed"

feature_development:
  triggers: ["feature", "spec", "requirement", "implement", "design", "plan"]
  workflow: "create-spec-lite.md"
  context_load: ["mission-lite.md", "approved-tech-stack.md", "project-context"]
  escalation: "create-spec.md if complex strategic alignment needed"

implementation_execution:
  triggers: ["build", "code", "execute", "implement", "task", "TDD", "develop"]
  workflow: "execute-tasks-lite.md"
  context_load: ["approved-tech-stack.md", "current-spec-context"]
  escalation: "execute-tasks.md if cross-project coordination needed"

codebase_analysis:
  triggers: ["analyze", "understand", "document", "assess", "review"]
  workflow: "analyze-product-lite.md"
  context_load: ["mission-lite.md", "vision-lite.md", "approved-tech-stack.md"]
  escalation: "analyze-product.md if comprehensive framework needed"

cross_project_integration:
  triggers: ["integrate", "connect", "orchestrate", "coordinate", "multiple"]
  workflow: "orchestrate-integration-lite.md"  
  context_load: ["mission-lite.md", "approved-tech-stack.md", "multi-project-scan"]
  escalation: "orchestrate-integration.md if full infrastructure registry needed"
```

## Technology Standards Navigation

### Smart Technology Detection → Context Loading
```yaml
# Technology detection drives conditional context loading

cloudflare_stack:
  detection_patterns: ["wrangler.toml", "worker.js", "D1", "R2", "KV", "vectorize"]
  standards_path: ".context/standards/tech-stack/cloudflare/CLAUDE.md"
  templates_path: ".context/templates/tech-stack/cloudflare/CLAUDE.md"
  lite_loading: ["cloudflare-workers-lite.md", "cloudflare-d1-lite.md"]

nextjs_stack:
  detection_patterns: ["next.config.*", "app/", "middleware.ts", "layout.tsx"]
  standards_path: ".context/standards/tech-stack/nextjs/CLAUDE.md"
  templates_path: ".context/templates/tech-stack/nextjs/CLAUDE.md"  
  lite_loading: ["nextjs-app-router-lite.md"]

database_stack:
  detection_patterns: ["schema.sql", "migrations/", "*.db", "database.yml"]
  standards_path: ".context/standards/tech-stack/database/CLAUDE.md"
  templates_path: ".context/templates/tech-stack/database/CLAUDE.md"
  lite_loading: ["database-patterns-lite.md"]

ai_coordination_stack:
  detection_patterns: [".mcp.json", "mcp-server", "agent-", "coordination"]
  standards_path: ".context/standards/tech-stack/ai-coordination/CLAUDE.md"
  templates_path: ".context/templates/tech-stack/ai-coordination/CLAUDE.md"
  lite_loading: ["ai-coordination-lite.md"]
```

## Organizational Alignment Validation

### Mission Alignment Check (Quick Reference)
**Source**: mission-lite.md (79 words)
```
Build AI-native development frameworks and automation tools that accelerate 
software delivery while maintaining enterprise-grade quality and security standards.

Key Validation Questions:
- Does this work accelerate software delivery?
- Are enterprise-grade quality standards maintained?
- Does this align with AI-native development approach?
```

### Technology Approval Validation  
**Source**: approved-tech-stack.md
```yaml
organizational_requirements:
  regions: ["canadacentral"]  # Data residency requirement
  naming_conventions: "{environment}-{workload}-{resource-type}-{instance}"
  security_standards: "enterprise-grade encryption, multi-tenant isolation"
  deployment_patterns: "serverless-first, edge-optimized"
```

## Navigation Paths

### Navigate Down (L1 Project Context)
- **Modern Projects**: `.claude/CLAUDE.md` - Project intent navigation
- **Legacy Projects**: `.context/project/CLAUDE.md` - Project context navigation
- **Workflow Execution**: `.context/workflows/CLAUDE.md` - Process navigation

### Navigate Down (L2 Implementation Context)  
- **Technology-Specific**: `.context/standards/tech-stack/{technology}/CLAUDE.md`
- **Template Resources**: `.context/templates/tech-stack/{technology}/CLAUDE.md`
- **Active Specifications**: `.context/specs/{current-spec}/CLAUDE.md`

### Navigate Up (Global Context)
- **Global Business OS**: `~/.claude/CLAUDE.md` - Cross-project coordination
- **Global Standards**: `@/Users/devon/dotfiles/packages/context/.context/` - Centralized standards

---

**Navigation Summary**: This L0 context provides organizational alignment and intelligent routing. For project-specific work, navigate to L1 context. For implementation details, navigate to L2 technology-specific context.