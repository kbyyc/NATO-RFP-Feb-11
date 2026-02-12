# Phase 3: ISA/IEC 62443 Compliance Roadmap

> Systematic Path to Target Security Levels
> Timeline: Weeks 9-10
> RFP #2025-36 - City of Camrose

## Objective

Develop a prioritized, phased roadmap for achieving ISA/IEC 62443 compliance across all SCADA zones, transitioning from current state (typically SL 0-1) to target security levels (SL 2-3) through systematic implementation of Foundational Requirements.

## ISA/IEC 62443 Compliance Framework

### Security Levels (SL) Overview

**Security Level Definitions**

- **SL 0**: No specific security requirements
- **SL 1**: Protection against casual or coincidental violation
- **SL 2**: Protection against intentional violation using simple means with low resources, skills, and motivation
- **SL 3**: Protection against intentional violation using sophisticated means with moderate resources, skills, and motivation
- **SL 4**: Protection against intentional violation using sophisticated means with extended resources, skills, and motivation

**Target Security Levels for City of Camrose**

Based on Phase 1 risk assessment findings:

- **Critical Process Zones** (WTP, WWTP, Critical Lift Stations): **SL 2-3**
  - Justification: High consequence of compromise (public health, environmental impact)
  - Threat level: Nation-state actors, cybercriminals targeting critical infrastructure

- **Standard Process Zones** (Standard Lift Stations, Boosters, Stormwater): **SL 1-2**
  - Justification: Moderate consequence, redundancy available
  - Threat level: Opportunistic attacks, insider threats

- **Supervisory Zones** (SCADA Servers, HMIs, Historians): **SL 2**
  - Justification: Gateway to control systems, significant data access
  - Threat level: Targeted attacks seeking control or intelligence

### Foundational Requirements (FR) Framework

ISA/IEC 62443-3-3 defines seven Foundational Requirements with specific technical controls:

**FR 1: Identification and Authentication Control (IAC)**
- **Purpose**: Verify identity of users, processes, and devices
- **Key Controls**:
  - Unique user identification
  - Multi-factor authentication for privileged access
  - Device authentication and authorization
  - Password complexity and lifecycle management

**FR 2: Use Control (UC)**
- **Purpose**: Enforce authorized actions and prevent unauthorized activities
- **Key Controls**:
  - Role-based access control (RBAC)
  - Least privilege principles
  - Authorization enforcement for all actions
  - Session management and timeout controls

**FR 3: System Integrity (SI)**
- **Purpose**: Ensure system operates without unauthorized modification
- **Key Controls**:
  - Malware protection and detection
  - Security patch management
  - Configuration change control
  - Software and firmware integrity verification
  - Audit log integrity protection

**FR 4: Data Confidentiality (DC)**
- **Purpose**: Protect information from unauthorized disclosure
- **Key Controls**:
  - Encryption in transit (TLS, IPsec, MACsec)
  - Encryption at rest for sensitive data
  - Secure credential storage
  - Network traffic confidentiality

**FR 5: Restricted Data Flow (RDF)**
- **Purpose**: Segment networks and control information flow
- **Key Controls**:
  - Network segmentation (zones and conduits)
  - Firewall rules and access control lists
  - Application-layer filtering
  - Denial of service prevention

**FR 6: Timely Response to Events (TRE)**
- **Purpose**: Detect, report, and respond to security events
- **Key Controls**:
  - Security event logging and monitoring
  - Audit log retention and protection
  - Security event detection (IDS/IPS)
  - Incident response capabilities
  - Security event correlation and analysis

**FR 7: Resource Availability (RA)**
- **Purpose**: Ensure availability of SCADA systems and networks
- **Key Controls**:
  - Backup and recovery procedures
  - Redundancy for critical systems
  - Capacity planning and resource management
  - DoS attack mitigation
  - Fault tolerance and resilience

## Current State Assessment

### Baseline Security Posture (From Phase 1 Assessment)

**Current Security Level by Zone**: Typically **SL 0-1**

**Current FR Implementation Status** (Typical Municipal SCADA Environment):

| Foundational Requirement | Current State | Gap Severity |
|-------------------------|---------------|--------------|
| FR 1 - Identity & Auth | Partially Implemented | HIGH |
| FR 2 - Use Control | Minimally Implemented | HIGH |
| FR 3 - System Integrity | Partially Implemented | CRITICAL |
| FR 4 - Data Confidentiality | Minimally Implemented | MEDIUM |
| FR 5 - Restricted Data Flow | Minimally Implemented | CRITICAL |
| FR 6 - Timely Response | Minimally Implemented | HIGH |
| FR 7 - Resource Availability | Partially Implemented | MEDIUM |

**Common Gaps Identified**:
- ❌ Shared administrator accounts (no unique user identification)
- ❌ No multi-factor authentication for SCADA access
- ❌ Flat network architecture (minimal segmentation)
- ❌ Inconsistent patch management (outdated firmware)
- ❌ Limited security event logging and monitoring
- ❌ Unencrypted communications between SCADA components
- ❌ Lack of application whitelisting or malware protection
- ❌ No formal incident response plan for SCADA

## Compliance Roadmap Development

### Prioritization Framework

**Risk-Based Prioritization**
1. **Quick Wins**: High security impact, low implementation complexity, low cost
2. **Critical Path**: Prerequisites for other improvements, foundational capabilities
3. **High Impact**: Significant risk reduction, addresses critical vulnerabilities
4. **Strategic**: Long-term improvements, enablers for advanced capabilities

**Consideration Factors**:
- **Security Impact**: Risk score reduction from Phase 1 assessment
- **Implementation Complexity**: Technical difficulty and operational disruption
- **Cost**: Capital and operational expenditure required
- **Dependencies**: Prerequisites and sequencing requirements
- **Regulatory Drivers**: Compliance mandates with specific timelines
- **Operational Impact**: Effect on water/wastewater service delivery

### Phased Compliance Roadmap

## Phase A: Foundation and Quick Wins (Months 1-6)

**Objective**: Establish security fundamentals and achieve quick risk reductions

### FR 1 - Identity and Authentication (SL 1 → SL 2)

**A1.1: Eliminate Shared Accounts** (Month 1)
- Create unique user accounts for all SCADA operators and engineers
- Disable or remove shared "admin" and "operator" accounts
- Implement account provisioning and de-provisioning procedures
- **Impact**: Enables accountability and audit trail

**A1.2: Strengthen Password Policies** (Month 1-2)
- Enforce minimum 12-character complex passwords
- Implement 90-day password rotation
- Configure account lockout after failed login attempts
- Deploy password management tools for secure storage
- **Impact**: Reduces credential compromise risk

**A1.3: Implement Multi-Factor Authentication** (Month 3-4)
- Deploy MFA for all remote access (VPN, RDP)
- Implement MFA for privileged SCADA accounts (administrators, engineers)
- Consider hardware tokens for highest-privilege accounts
- **Impact**: Prevents unauthorized access even with stolen credentials

### FR 5 - Restricted Data Flow (SL 0 → SL 2)

**A5.1: Deploy Industrial Firewalls** (Month 2-4)
- Install firewalls at critical zone boundaries (OT/IT, SCADA/Process Control)
- Implement default-deny firewall rules
- Create explicit allow rules for required communications only
- **Impact**: Immediate containment of lateral movement

**A5.2: Basic Network Segmentation** (Month 3-5)
- Separate SCADA network from corporate IT network
- Isolate critical process zones (WTP, WWTP) from standard zones
- Implement VLAN segmentation where fiber/copper separation not feasible
- **Impact**: Limits blast radius of security incidents

### FR 6 - Timely Response to Events (SL 0 → SL 1)

**A6.1: Enable Security Event Logging** (Month 1-2)
- Configure SCADA servers, HMIs, and PLCs to generate audit logs
- Enable Windows Security Event Logging on all workstations/servers
- Configure firewall logging for all permitted and denied traffic
- **Impact**: Creates visibility for incident detection and investigation

**A6.2: Centralized Log Collection** (Month 4-6)
- Deploy SIEM or log management platform
- Configure log forwarding from all SCADA components
- Implement log retention (minimum 90 days, target 1 year)
- **Impact**: Enables correlation and long-term forensic analysis

### FR 3 - System Integrity (SL 0 → SL 1)

**A3.1: Establish Patch Management Process** (Month 2-3)
- Inventory all software and firmware versions
- Subscribe to vendor security advisories
- Create patch testing and approval process
- Document patching procedures for SCADA systems
- **Impact**: Foundation for systematic vulnerability remediation

**A3.2: Deploy Antivirus on SCADA Workstations** (Month 3-4)
- Select SCADA-compatible antivirus solution (tested for performance)
- Deploy to all Windows-based SCADA workstations and servers
- Configure for minimal performance impact (exclude real-time scanning of control files)
- **Impact**: Protects against commodity malware

**Expected Outcomes - Phase A**:
- ✅ Security Level improvement: SL 0 → SL 1 across all zones
- ✅ Critical gaps addressed: Shared accounts eliminated, firewalls deployed, logging enabled
- ✅ Risk reduction: 30-40% reduction in high/critical risk scores
- ✅ Quick wins: Visible security improvements with manageable operational impact

## Phase B: Enhanced Protection (Months 7-12)

**Objective**: Achieve SL 2 for critical zones and implement comprehensive FR coverage

### FR 5 - Restricted Data Flow (SL 1 → SL 2)

**B5.1: Advanced Network Segmentation** (Month 7-9)
- Implement zone and conduit architecture per Phase 2 design
- Deploy zone firewalls for critical process control zones
- Establish DMZ architecture for OT/IT data exchange
- Configure micro-segmentation for highest-criticality assets
- **Impact**: Defense-in-depth network architecture

**B5.2: Industrial IDS/IPS Deployment** (Month 8-10)
- Deploy passive industrial network monitoring (Nozomi, Claroty, Dragos)
- Establish baseline behavioral profiles for SCADA traffic
- Configure alerts for protocol anomalies and policy violations
- Integrate with SIEM for correlation
- **Impact**: Detects sophisticated attacks and insider threats

### FR 3 - System Integrity (SL 1 → SL 2)

**B3.1: Application Whitelisting** (Month 7-9)
- Deploy application whitelisting on all SCADA workstations and HMIs
- Create approved application list (Studio 5000, FactoryTalk, etc.)
- Configure learning mode followed by enforcement mode
- Establish change management for application updates
- **Impact**: Prevents execution of unauthorized code and malware

**B3.2: Configuration Management** (Month 9-11)
- Implement version control for PLC programs and HMI configurations
- Deploy configuration change detection and alerting
- Establish baseline configurations for all SCADA components
- Create change control process with approval workflow
- **Impact**: Detects unauthorized modifications, enables rollback

**B3.3: Systematic Patch Deployment** (Month 10-12)
- Execute phased patching of critical vulnerabilities (from Phase 1)
- Upgrade obsolete firmware on PLCs and HMIs
- Deploy OS security updates on SCADA servers and workstations
- Establish ongoing patch management schedule (monthly/quarterly)
- **Impact**: Eliminates known vulnerabilities systematically

### FR 2 - Use Control (SL 0 → SL 2)

**B2.1: Role-Based Access Control** (Month 7-8)
- Define SCADA user roles (operator, engineer, administrator, read-only)
- Implement RBAC in SCADA applications and HMIs
- Configure least-privilege permissions by role
- Document role definitions and permission assignments
- **Impact**: Limits damage from compromised or insider accounts

**B2.2: Privileged Access Management** (Month 9-10)
- Deploy jump servers or PAM solution for administrative access
- Implement session recording for privileged activities
- Require approval workflow for elevated access
- **Impact**: Controls and monitors high-risk administrative actions

### FR 4 - Data Confidentiality (SL 0 → SL 2)

**B4.1: Encrypt SCADA Communications** (Month 8-10)
- Implement TLS for OPC-UA and web-based HMI access
- Deploy VPN for all remote access (replace direct RDP/TeamViewer)
- Configure MACsec or IPsec for critical inter-zone communications
- **Impact**: Protects against eavesdropping and man-in-the-middle attacks

**B4.2: Database Encryption** (Month 11-12)
- Enable encryption at rest for SCADA historians and configuration databases
- Implement encrypted backups for all SCADA data
- Secure credential stores (replace plaintext passwords)
- **Impact**: Protects sensitive data from unauthorized disclosure

### FR 6 - Timely Response to Events (SL 1 → SL 2)

**B6.1: Security Monitoring and Alerting** (Month 7-9)
- Configure SIEM correlation rules for SCADA-specific threats
- Establish alert escalation and response procedures
- Integrate threat intelligence feeds (ICS-CERT, vendor advisories)
- Conduct tabletop incident response exercises
- **Impact**: Enables rapid detection and response to security events

**B6.2: Incident Response Plan** (Month 10-11)
- Develop SCADA-specific incident response plan
- Define roles and responsibilities (City staff, vendors, emergency services)
- Establish communication protocols and escalation paths
- Conduct incident simulation and plan validation
- **Impact**: Ensures coordinated, effective response to incidents

### FR 7 - Resource Availability (SL 1 → SL 2)

**B7.1: Backup and Recovery Enhancement** (Month 8-9)
- Implement automated, encrypted backups of all SCADA components
- Establish offsite backup storage with tested recovery procedures
- Document recovery time objectives (RTO) and recovery point objectives (RPO)
- Conduct disaster recovery testing exercises
- **Impact**: Ensures rapid recovery from ransomware or system failures

**Expected Outcomes - Phase B**:
- ✅ Security Level achievement: SL 2 for critical zones, SL 1-2 for standard zones
- ✅ Comprehensive FR coverage: All seven FRs addressed with systematic controls
- ✅ Risk reduction: 60-70% reduction in high/critical risk scores from baseline
- ✅ Mature security posture: Defense-in-depth architecture with monitoring and response

## Phase C: Advanced Capabilities (Months 13-18)

**Objective**: Achieve SL 3 for highest-criticality zones and implement advanced security capabilities

### FR 5 - Restricted Data Flow (SL 2 → SL 3)

**C5.1: Unidirectional Security Gateways** (Month 13-15)
- Deploy data diodes for critical read-only data flows (SCADA to business intelligence)
- Implement hardware-enforced unidirectional communication
- Establish secure replication architecture for historians
- **Impact**: Eliminates attack path from IT network to critical control systems

### FR 1 - Identity and Authentication (SL 2 → SL 3)

**C1.1: Certificate-Based Authentication** (Month 14-16)
- Implement PKI infrastructure for device and user authentication
- Deploy smart cards or hardware tokens for privileged access
- Configure certificate-based device authentication for PLCs and HMIs
- **Impact**: Strongest authentication, resistant to credential theft

### FR 6 - Timely Response to Events (SL 2 → SL 3)

**C6.1: Advanced Threat Detection** (Month 15-17)
- Deploy machine learning-based anomaly detection for SCADA traffic
- Implement user and entity behavior analytics (UEBA)
- Integrate deception technologies (honeypots for SCADA networks)
- **Impact**: Detects zero-day exploits and advanced persistent threats

### Continuous Improvement (Ongoing)

**C7.1: Security Maturity Enhancement**
- Regular penetration testing and red team exercises
- Security awareness training for operators and engineers
- Continuous monitoring and threat hunting
- Annual ISA/IEC 62443 compliance assessments
- **Impact**: Sustains and improves security posture over time

**Expected Outcomes - Phase C**:
- ✅ Security Level achievement: SL 3 for WTP/WWTP critical process zones
- ✅ Advanced capabilities: ML-based detection, certificate authentication, data diodes
- ✅ Risk reduction: 80-90% reduction in high/critical risk scores from baseline
- ✅ Industry-leading posture: Exceeds typical municipal SCADA security maturity

## Implementation Success Factors

### Operational Continuity

- **Phased Rollout**: Implement changes incrementally, one zone at a time
- **Testing First**: Pilot all changes in non-critical environments before production
- **Maintenance Windows**: Schedule disruptive changes during planned maintenance
- **Rollback Plans**: Document and test rollback procedures for all changes
- **Communication**: Provide advance notice to operations staff for all changes

### Resource Requirements

**Personnel**
- City IT/OT staff: 0.5-1.0 FTE for coordination and testing
- External integrator: 2-3 FTE for Phase A, 3-4 FTE for Phase B, 1-2 FTE for Phase C
- Vendor support: On-call for PLC/SCADA platform-specific work

**Budget Framework** (High-Level Estimates)
- **Phase A (Months 1-6)**: $150,000 - $250,000
  - Industrial firewalls, MFA solution, SIEM platform, consulting services
- **Phase B (Months 7-12)**: $300,000 - $500,000
  - Industrial IDS/IPS, application whitelisting, PAM solution, encryption infrastructure, consulting services
- **Phase C (Months 13-18)**: $200,000 - $350,000
  - Data diodes, PKI infrastructure, advanced threat detection, consulting services
- **Total 18-Month Program**: $650,000 - $1,100,000

### Governance and Oversight

- **Steering Committee**: Monthly review of progress, risks, and decisions
- **Technical Working Group**: Bi-weekly coordination of implementation activities
- **Change Advisory Board**: Review and approve all configuration changes
- **Executive Reporting**: Quarterly updates on security posture improvement

## Compliance Validation

### ISA/IEC 62443-3-3 Assessment

**Self-Assessment Methodology**
- Systematic review of each Foundational Requirement control
- Evidence collection (configurations, logs, policies, procedures)
- Gap identification and remediation planning
- Documentation of compliance status

**Third-Party Assessment** (Recommended for SL 3)
- Independent evaluation by certified ISA/IEC 62443 assessor
- Penetration testing to validate security controls
- Compliance certification documentation
- Provides assurance to stakeholders and insurers

### Metrics and Reporting

**Security Posture Metrics**
- Percentage of FR controls implemented by Security Level
- Number of high/critical vulnerabilities remediated
- Mean time to detect (MTTD) and respond (MTTR) to security events
- Security event volume and trend analysis

**Compliance Metrics**
- Zones achieving target Security Levels
- FR implementation percentage by zone
- Audit findings and remediation status
- Training completion and awareness assessment scores

---

*This compliance roadmap provides a systematic, risk-based path to ISA/IEC 62443 compliance that balances security improvement with operational continuity and budget realities.*
