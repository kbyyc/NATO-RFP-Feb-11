# Phase 4: Implementation Planning and Budget Framework

> Practical Execution Strategy with Minimal Operational Disruption
> Timeline: Weeks 11-12
> RFP #2025-36 - City of Camrose

## Objective

Develop detailed implementation plans, budget frameworks, and project management approaches that enable the City of Camrose to execute the cybersecurity roadmap systematically while maintaining operational continuity of critical water and wastewater services.

## Implementation Philosophy

### Core Principles

**Operational Continuity First**
- All cybersecurity improvements must maintain 24/7 water/wastewater service delivery
- Changes scheduled during planned maintenance windows whenever possible
- Comprehensive testing before production deployment
- Documented rollback procedures for all changes

**Risk-Based Prioritization**
- Highest-risk vulnerabilities addressed first within each phase
- Quick wins implemented early to demonstrate value
- Critical infrastructure protections prioritized over nice-to-have features
- Resource allocation aligned with risk reduction impact

**Incremental Progress**
- Small, manageable changes rather than large disruptive projects
- One zone at a time approach for network segmentation
- Pilot deployments on non-critical systems before critical infrastructure
- Continuous feedback and adjustment based on operational experience

**Stakeholder Engagement**
- Operations staff involved in planning and testing
- Regular communication of changes and expected impacts
- Training integrated with implementation activities
- Feedback loops for continuous improvement

## Implementation Framework

### Week 11: Detailed Implementation Planning

**Project Scope Definition**

For each compliance roadmap phase (A, B, C from Phase 3):

**Scope Documentation**
- Detailed work breakdown structure (WBS) with all tasks and subtasks
- Deliverable specifications with acceptance criteria
- Resource requirements (personnel, equipment, budget)
- Success metrics and key performance indicators (KPIs)

**Dependency Mapping**
- Technical dependencies (e.g., firewall deployment before segmentation)
- Operational dependencies (maintenance windows, staff availability)
- Procurement dependencies (lead times for equipment delivery)
- Sequential vs. parallel execution opportunities

**Risk Assessment**
- Implementation risks (outage, performance degradation, user error)
- Mitigation strategies for each identified risk
- Contingency plans for high-impact scenarios
- Risk acceptance criteria and escalation thresholds

### Implementation Sequencing

**Phase A: Foundation and Quick Wins** (Months 1-6)

**Month 1: Identity and Authentication Quick Wins**
- Week 1-2: User account creation, shared account elimination
- Week 3-4: Password policy enforcement, account lockout configuration
- **Operational Impact**: Minimal - policy changes only
- **Resource**: City IT staff (0.5 FTE), external consultant (0.25 FTE)

**Month 2: Firewall Procurement and Preparation**
- Week 1-2: Finalize firewall specifications, issue RFP/quotes
- Week 3-4: Vendor selection, order placement, delivery scheduling
- **Operational Impact**: None - procurement phase
- **Resource**: City procurement staff, external consultant for spec review

**Month 3: Multi-Factor Authentication Deployment**
- Week 1-2: MFA solution selection and procurement
- Week 3: Pilot deployment for remote access (5-10 users)
- Week 4: Expand to all remote access users
- **Operational Impact**: Low - improves security of existing remote access
- **Resource**: City IT staff (0.5 FTE), MFA vendor support

**Month 4: Firewall Deployment - Phase 1 (OT/IT Boundary)**
- Week 1: Pre-deployment testing in lab environment
- Week 2: Install firewall hardware at OT/IT boundary
- Week 3: Configure initial rules (permissive initially)
- Week 4: Gradual rule tightening, monitoring, and optimization
- **Operational Impact**: Moderate - potential connectivity issues during tuning
- **Resource**: External integrator (1.0 FTE), City IT/OT staff (0.5 FTE each)

**Month 5: Network Segmentation - Basic VLAN Implementation**
- Week 1-2: VLAN design finalization and switch configuration preparation
- Week 3: Implement VLAN segmentation on non-critical systems (stormwater, metering)
- Week 4: Validation and monitoring before critical system migration
- **Operational Impact**: Low - starts with non-critical systems
- **Resource**: External integrator (1.0 FTE), City IT staff (0.5 FTE)

**Month 6: Logging and SIEM Foundation**
- Week 1-2: SIEM platform deployment (server, software, initial config)
- Week 3: Configure log forwarding from SCADA servers and firewalls
- Week 4: Baseline alert configuration and dashboard creation
- **Operational Impact**: Minimal - passive monitoring
- **Resource**: SIEM vendor professional services, City IT staff (0.25 FTE)

**Phase A Checkpoint Review**
- Security posture assessment (SL 0 → SL 1 achievement validation)
- Operational impact review with City staff
- Budget vs. actual expenditure analysis
- Lessons learned and Phase B refinements

**Phase B: Enhanced Protection** (Months 7-12)

**Month 7-8: Zone Firewall Deployment**
- Month 7: Deploy zone firewalls for critical process zones (WTP, WWTP)
- Month 8: Deploy firewalls for supervisory and support zones
- **Scheduling**: One facility per week during scheduled maintenance windows
- **Operational Impact**: Moderate - requires brief outages for installation
- **Resource**: External integrator (2.0 FTE), City staff (1.0 FTE)

**Month 8-9: Industrial IDS/IPS Deployment**
- Month 8: Deploy passive monitoring sensors in critical zones
- Month 9: Baseline behavioral profiling and alert tuning
- **Operational Impact**: Minimal - passive monitoring (no inline blocking initially)
- **Resource**: IDS/IPS vendor professional services, external consultant (0.5 FTE)

**Month 9-10: Application Whitelisting and Configuration Management**
- Month 9: Application inventory and whitelisting policy creation
- Month 10: Deployment to SCADA workstations and HMIs (learning mode first)
- **Operational Impact**: Low initially, potential application blocking during enforcement
- **Resource**: External consultant (1.0 FTE), City IT staff (0.5 FTE)

**Month 10-11: Systematic Patch Deployment**
- Month 10: Patch testing on non-production systems
- Month 11: Phased deployment to production (non-critical first)
- **Operational Impact**: Moderate - requires reboots and testing
- **Resource**: City IT/OT staff (1.0 FTE), vendor support as needed

**Month 11-12: Encryption and Access Control Enhancements**
- Month 11: Implement TLS for OPC-UA and web-based HMI access
- Month 12: Deploy VPN for all remote access, decommission direct RDP
- **Operational Impact**: Moderate - changes remote access workflows
- **Resource**: External integrator (1.0 FTE), City IT staff (0.5 FTE)

**Phase B Checkpoint Review**
- Security Level achievement validation (SL 2 for critical zones)
- Risk score reduction quantification
- User feedback and workflow optimization
- Phase C refinement and go/no-go decision

**Phase C: Advanced Capabilities** (Months 13-18)

Detailed planning deferred until Phase B completion, with general framework:

**Month 13-15: Unidirectional Security Gateways**
- Data diode deployment for SCADA-to-IT data flows
- Historian replication architecture implementation

**Month 14-16: Certificate-Based Authentication**
- PKI infrastructure deployment
- Smart card or hardware token rollout for privileged users

**Month 15-17: Advanced Threat Detection**
- ML-based anomaly detection implementation
- User and entity behavior analytics (UEBA) deployment

**Month 18: Final Assessment and Handoff**
- Comprehensive ISA/IEC 62443 compliance assessment
- Third-party penetration testing and validation
- Final documentation and knowledge transfer

### Week 12: Budget Framework Development

## Budget Framework

### Capital Expenditures (CapEx)

**Phase A: Foundation and Quick Wins** ($150,000 - $250,000)

| Category | Items | Estimated Cost |
|----------|-------|----------------|
| Industrial Firewalls | 2x redundant firewalls for OT/IT boundary | $40,000 - $60,000 |
| Multi-Factor Authentication | MFA solution (hardware tokens, software licenses) | $15,000 - $25,000 |
| SIEM Platform | SIEM software licenses, server hardware | $30,000 - $50,000 |
| Network Equipment | Managed switches for VLAN segmentation | $20,000 - $30,000 |
| Professional Services | External integrator and consulting (6 months) | $40,000 - $75,000 |
| Training | Initial security awareness and technical training | $5,000 - $10,000 |

**Phase B: Enhanced Protection** ($300,000 - $500,000)

| Category | Items | Estimated Cost |
|----------|-------|----------------|
| Zone Firewalls | 6-8 firewalls for critical zone boundaries | $80,000 - $120,000 |
| Industrial IDS/IPS | Passive network monitoring sensors and software | $60,000 - $100,000 |
| Application Whitelisting | Endpoint protection licenses for all SCADA workstations | $15,000 - $25,000 |
| Encryption Infrastructure | VPN gateways, TLS certificate management | $20,000 - $35,000 |
| PAM Solution | Privileged access management platform | $30,000 - $50,000 |
| Configuration Management | Version control and change detection tools | $15,000 - $25,000 |
| Professional Services | External integrator and consulting (6 months) | $75,000 - $135,000 |
| Training | Advanced technical and incident response training | $5,000 - $10,000 |

**Phase C: Advanced Capabilities** ($200,000 - $350,000)

| Category | Items | Estimated Cost |
|----------|-------|----------------|
| Unidirectional Gateways | Data diodes for critical data flows | $50,000 - $80,000 |
| PKI Infrastructure | Certificate authority, smart cards, readers | $30,000 - $50,000 |
| Advanced Threat Detection | ML-based anomaly detection, UEBA platform | $40,000 - $70,000 |
| Deception Technologies | SCADA honeypots and deception infrastructure | $20,000 - $30,000 |
| Professional Services | External integrator and consulting (6 months) | $50,000 - $100,000 |
| Third-Party Assessment | ISA/IEC 62443 compliance assessment and pentesting | $10,000 - $20,000 |

**Total 18-Month CapEx**: **$650,000 - $1,100,000**

### Operational Expenditures (OpEx)

**Annual Recurring Costs** (Post-Implementation)

| Category | Description | Estimated Annual Cost |
|----------|-------------|----------------------|
| Software Licenses | SIEM, IDS/IPS, endpoint protection annual renewals | $40,000 - $60,000 |
| Vendor Support | Hardware and software maintenance contracts | $30,000 - $50,000 |
| Staff Training | Annual security training and certifications | $10,000 - $15,000 |
| Compliance Assessment | Annual ISA/IEC 62443 self-assessment or audit | $5,000 - $10,000 |
| Patch Management | Vendor support for critical patch testing and deployment | $10,000 - $15,000 |
| Incident Response Retainer | On-call cybersecurity support (optional) | $15,000 - $25,000 |

**Total Annual OpEx**: **$110,000 - $175,000**

### Cost-Benefit Analysis

**Risk Reduction Value**

Based on Phase 1 risk assessment (using typical municipal SCADA risk profile):

**Current State Risk Exposure**
- High/Critical vulnerabilities: 25-35 findings
- Average risk score: 18/25 (72% risk level)
- Estimated financial impact of incident: $2M - $5M
  - Service disruption costs
  - Incident response and recovery
  - Regulatory penalties
  - Reputation damage
  - Potential litigation

**Phase A Risk Reduction** (30-40% reduction)
- Risk score improvement: 18 → 12 (48% risk level)
- Estimated residual risk: $1.2M - $3M
- **Value of Risk Reduction**: $800K - $2M

**Phase B Risk Reduction** (60-70% cumulative reduction)
- Risk score improvement: 18 → 7 (28% risk level)
- Estimated residual risk: $600K - $1.5M
- **Cumulative Value of Risk Reduction**: $1.8M - $3.5M

**Phase C Risk Reduction** (80-90% cumulative reduction)
- Risk score improvement: 18 → 3 (12% risk level)
- Estimated residual risk: $200K - $600K
- **Total Value of Risk Reduction**: $2.4M - $4.4M

**Return on Investment (ROI)**

- **Total Investment**: $650K - $1.1M (CapEx) + $110K - $175K annual (OpEx)
- **Risk Reduction Value**: $2.4M - $4.4M (avoided incident costs)
- **3-Year ROI**: 120% - 250% (depending on incident probability assumptions)
- **Break-Even**: 6-18 months (if single major incident avoided)

**Additional Benefits** (Not Quantified)
- Insurance premium reductions (cyber liability insurance)
- Regulatory compliance and reduced audit findings
- Improved operational efficiency (better visibility, monitoring)
- Enhanced ability to attract cybersecurity talent
- Competitive advantage in public perception (security-conscious municipality)

### Funding Strategies

**Capital Budget Integration**
- Align with City's multi-year capital planning cycle
- Phased approach allows budget spreading across multiple fiscal years
- Phase A (Year 1): $150K - $250K
- Phase B (Year 2): $300K - $500K
- Phase C (Year 3): $200K - $350K

**Grant Opportunities**
- Infrastructure Canada grants (critical infrastructure protection)
- Provincial cybersecurity funding programs
- Federal critical infrastructure resilience funding
- Water/wastewater infrastructure improvement grants

**Shared Services Model**
- Regional collaboration with neighboring municipalities
- Shared SIEM or SOC services to reduce per-municipality costs
- Cooperative procurement for volume discounts

**Risk Transfer (Insurance)**
- Cyber liability insurance to transfer residual risk
- Demonstrate due diligence through ISA/IEC 62443 compliance for better rates
- Insurance requirement may drive partial funding justification

## Project Management Approach

### Governance Structure

**Steering Committee** (Monthly Meetings)
- **Membership**: City CAO/Director, Public Works Director, IT Manager, Project Lead
- **Responsibilities**:
  - Strategic direction and priority decisions
  - Budget approval and reallocation
  - Risk acceptance and escalation resolution
  - Stakeholder communication and council updates

**Technical Working Group** (Bi-Weekly Meetings)
- **Membership**: City IT/OT staff, external integrator, vendor representatives
- **Responsibilities**:
  - Detailed implementation planning and coordination
  - Technical issue resolution
  - Testing and validation oversight
  - Operational impact assessment and mitigation

**Change Advisory Board** (Weekly or As-Needed)
- **Membership**: City IT Manager, OT lead, external integrator, operations supervisor
- **Responsibilities**:
  - Review and approve all configuration changes
  - Assess operational impact and scheduling
  - Approve rollback procedures before deployment
  - Emergency change authorization (24/7 on-call)

### Communication Plan

**Internal Communication**

**Operations Staff** (Water/Wastewater Operators)
- **Frequency**: Weekly updates during active implementation, monthly otherwise
- **Method**: Shift briefings, email summaries, training sessions
- **Content**: Upcoming changes, expected impacts, new procedures, training requirements

**Management** (City Leadership)
- **Frequency**: Monthly progress reports, quarterly executive briefings
- **Method**: Written reports, presentation to council/executive
- **Content**: Progress vs. plan, budget status, risk updates, success metrics

**IT/OT Staff** (Technical Teams)
- **Frequency**: Daily during active implementation, weekly otherwise
- **Method**: Stand-up meetings, collaboration tools (Teams, email)
- **Content**: Technical details, troubleshooting, coordination, lessons learned

**External Communication**

**Vendors and Integrators**
- **Frequency**: Weekly coordination calls, daily during active work
- **Method**: Project management tools, email, phone
- **Content**: Work schedules, deliverable status, issue escalation

**Regulatory Authorities** (If Required)
- **Frequency**: As required by regulations
- **Method**: Formal reporting, compliance documentation
- **Content**: Security posture improvements, incident notifications

### Quality Assurance

**Pre-Deployment Testing**
- All changes tested in non-production environment first
- Pilot deployments on non-critical systems before critical infrastructure
- Documented test plans with pass/fail criteria
- Peer review of configurations before deployment

**Post-Deployment Validation**
- Functional testing to confirm expected behavior
- Performance monitoring to detect degradation
- Security validation to confirm control effectiveness
- User acceptance testing with operations staff

**Documentation Requirements**
- As-built network diagrams and configurations
- Standard operating procedures (SOPs) for new security controls
- Troubleshooting guides and known issues
- Training materials and reference guides

**Lessons Learned**
- Post-implementation review for each major milestone
- Capture what worked well and what needs improvement
- Update implementation plans for subsequent phases
- Share knowledge across City departments and peer municipalities

## Minimal Disruption Strategies

### Operational Continuity Techniques

**Scheduled Maintenance Windows**
- Coordinate major changes with planned equipment maintenance
- Typical windows: 2:00 AM - 6:00 AM on weekdays (lowest demand)
- Extended windows available during annual facility shutdowns
- Emergency maintenance windows (4-8 hours) with 48-hour notice

**Redundancy and Failover**
- Deploy redundant firewalls and network equipment (HA pairs)
- Maintain parallel operation during transition periods (old and new systems)
- Staged cutover approach (one zone at a time, one facility at a time)
- Ability to revert to previous configuration within 15 minutes

**Phased Rollout**
- Start with non-critical systems (stormwater, metering) before critical (WTP, WWTP)
- Implement changes during low-demand seasons (fall/winter for water)
- One facility at a time rather than simultaneous citywide deployment
- Adequate soak time (1-2 weeks) to validate stability before next phase

**Communication and Training**
- Advance notice (minimum 1 week) for all changes affecting operations
- Pre-change briefings with operations staff (what to expect, who to call)
- On-site support during and after deployment (hot standby)
- Post-change debrief and feedback collection

### Rollback Procedures

**Mandatory Rollback Planning**
- Document rollback procedure for every change before deployment
- Test rollback procedure during pre-deployment validation
- Identify rollback decision criteria (performance degradation, failure, etc.)
- Assign rollback authority (who can make the call, escalation path)

**Rollback Triggers**
- Service disruption or degradation beyond acceptable thresholds
- Critical alarms or safety system impact
- Multiple operator reports of functionality issues
- Security control failure or unexpected behavior

**Rollback Execution**
- Execute documented rollback procedure
- Validate system restoration to previous state
- Document root cause and corrective action plan
- Reschedule change after addressing root cause

## Training and Knowledge Transfer

### Training Program Structure

**Phase A Training** (Months 1-6)

**Security Awareness Training** (All Staff)
- **Duration**: 2 hours
- **Audience**: All City staff with SCADA access (operators, engineers, administrators)
- **Content**: Cybersecurity basics, phishing awareness, password security, incident reporting
- **Delivery**: Online modules + in-person Q&A session

**MFA and New Authentication Training** (All Users)
- **Duration**: 1 hour
- **Audience**: All remote access users, SCADA administrators
- **Content**: MFA device usage, password manager training, account recovery procedures
- **Delivery**: Hands-on workshop with devices

**Firewall and Network Security Training** (IT/OT Staff)
- **Duration**: 4 hours
- **Audience**: City IT and OT staff responsible for network management
- **Content**: Firewall rule management, troubleshooting, log analysis, change procedures
- **Delivery**: Vendor-led training + hands-on lab exercises

**Phase B Training** (Months 7-12)

**SIEM and Security Monitoring** (IT/OT Staff)
- **Duration**: 8 hours (2 half-days)
- **Audience**: Staff responsible for security monitoring and incident response
- **Content**: SIEM dashboard usage, alert triage, investigation procedures, escalation
- **Delivery**: Vendor professional services + simulated incidents

**Application Whitelisting and Endpoint Security** (IT Staff)
- **Duration**: 4 hours
- **Audience**: IT staff managing SCADA workstations
- **Content**: Whitelisting policy management, exception handling, troubleshooting
- **Delivery**: Vendor training + hands-on exercises

**Incident Response Tabletop Exercise** (Leadership + Technical Staff)
- **Duration**: 4 hours
- **Audience**: Steering committee, IT/OT staff, operations supervisors
- **Content**: Simulated ransomware scenario, decision-making, communication, recovery
- **Delivery**: Facilitated tabletop exercise with external consultant

**Phase C Training** (Months 13-18)

**Advanced Threat Detection** (IT/OT Staff)
- **Duration**: 8 hours
- **Audience**: Security monitoring staff
- **Content**: Anomaly detection, threat hunting, advanced investigation techniques
- **Delivery**: Vendor training + real-world case studies

**PKI and Certificate Management** (IT Staff)
- **Duration**: 4 hours
- **Audience**: IT administrators
- **Content**: Certificate lifecycle management, troubleshooting, smart card support
- **Delivery**: Vendor training + hands-on lab

### Knowledge Transfer

**Documentation Deliverables**
- Standard Operating Procedures (SOPs) for all new security controls
- Network diagrams and configuration documentation (as-built)
- Troubleshooting guides and common issues
- Vendor contact lists and support escalation procedures
- Training materials and reference guides

**Ongoing Support**
- Post-implementation support period (30-90 days after each phase)
- On-call support during initial operational period
- Knowledge transfer sessions (shadowing, mentoring)
- Documentation of lessons learned and best practices

**Continuous Improvement**
- Annual security awareness refresher training
- Quarterly technical training on new threats and techniques
- Participation in industry groups (AWWA, ISA, local CISO networks)
- Conference attendance and professional development

---

*This implementation planning framework provides the City of Camrose with a clear, executable roadmap that balances security improvement with operational realities and budget constraints.*
