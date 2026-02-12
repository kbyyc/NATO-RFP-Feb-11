# Phase 1: Security Assessment Methodology

> Comprehensive SCADA Security Posture Evaluation
> Timeline: Weeks 1-4
> RFP #2025-36 - City of Camrose

## Objective

Conduct a thorough, non-disruptive assessment of the City of Camrose's SCADA infrastructure security posture across all 14+ facilities, establishing baseline security state and identifying critical vulnerabilities requiring remediation.

## Assessment Framework

### ISA/IEC 62443-2-1 Security Program Requirements

Our assessment methodology aligns with ISA/IEC 62443-2-1 (Security Program Requirements for IACS Asset Owners):

- **Security Risk Assessment** (SR 2.1): Identify and document security risks
- **System Security Requirements** (SR 2.2): Define security requirements for all systems
- **Detailed Security Design** (SR 2.3): Document current security architecture
- **Implementation Guidance** (SR 2.4): Identify gaps and remediation pathways

### NIST Cybersecurity Framework - Identify Function

Complementing ISA/IEC 62443 with NIST's Identify function:

- **Asset Management (ID.AM)**: Inventory all SCADA assets with criticality classification
- **Business Environment (ID.BE)**: Understand operational priorities and constraints
- **Governance (ID.GV)**: Document current security policies and procedures
- **Risk Assessment (ID.RA)**: Quantify vulnerabilities and threat scenarios
- **Risk Management Strategy (ID.RM)**: Establish risk tolerance and acceptance criteria

## Assessment Methodology

### Week 1: Planning and Preparation

**Kickoff and Coordination**
- Conduct security assessment kickoff meeting with City stakeholders
- Review operational schedules to identify assessment windows
- Establish communication protocols and emergency procedures
- Obtain necessary network diagrams and documentation

**Existing Infrastructure Collaboration**
- **Leverage City's Existing Tools**: Work with operations teams to utilize current monitoring systems, network management platforms, and documentation repositories
- **Management of Change (MOC) Integration**: Follow City's established change control processes to minimize operational risk
- **Operational Team Partnership**: Collaborate with City SCADA operators and engineers who understand system behavior and acceptable assessment windows
- **Documentation Review**: Analyze existing network diagrams, system documentation, maintenance logs, incident history

**Tool Preparation and Testing**
- Configure passive network monitoring equipment (TAP/SPAN ports, read-only access)
- Prepare vulnerability scanning tools with SCADA-safe profiles (rate-limited, authenticated where possible)
- Set up secure data collection and analysis environment (isolated from production)
- Test all tools in non-production environment before operational use (test/QA systems if available)

**Scope Definition and Safety Protocols**
- Confirm facility access requirements and operational safety protocols
- Identify critical systems requiring special handling (water treatment = no active scanning)
- Establish emergency rollback procedures if assessment impacts operations
- Define assessment windows during low-usage periods (nights, weekends, planned maintenance)
- Establish assessment boundaries (OT networks, IT integration points)
- Define success criteria and completion checklist

### Industry Best Practices for Critical Infrastructure Assessment

**Collaborative Approach with Operations Teams**:

Our assessment methodology prioritizes **collaboration with City operations staff** to leverage existing knowledge, tools, and processes:

**Leverage Existing Infrastructure**:
- **Utilize City's Current Tools**: Work with existing monitoring systems, network management platforms, historian databases, and asset management software already deployed
- **Respect Operational Knowledge**: Partner with SCADA operators who understand normal system behavior, acceptable maintenance windows, and critical operational constraints
- **Integrate with Change Management**: Follow City's established Management of Change (MOC) processes to minimize operational risk and ensure proper authorization
- **Documentation Collaboration**: Build upon existing network diagrams, system documentation, maintenance procedures, and incident records

**Standard Precautions for Critical Infrastructure**:

Following water/wastewater industry best practices to eliminate operational risk:

**1. Passive-First Assessment Strategy**:
- **Primary Method**: Passive network monitoring (no packets injected into OT network)
- **Network TAPs/SPAN Ports**: Read-only traffic analysis without device interaction
- **Benefits**: Zero operational impact, continuous monitoring capability, complete traffic visibility
- **Tools**: Open-source (Wireshark, Zeek/Bro, tcpdump) + commercial (Claroty, Nozomi, vendor-agnostic)

**2. Timing and Scheduling Controls**:
- **Low-Usage Periods**: Schedule active assessments during nights, weekends, or low-demand periods
- **Maintenance Windows**: Align vulnerability scanning with planned maintenance when systems have redundancy
- **Operational Coordination**: Constant communication with operations staff during any active assessment
- **Abort Procedures**: Immediate stop capability if any operational impact detected

**3. Test Environment Validation**:
- **Preference**: Assess test/QA systems first if available (identical configuration to production)
- **Tool Validation**: Test scanning tools on non-production systems before operational use
- **Configuration Review**: Offline analysis of backed-up configurations (no live system interaction)
- **Simulation**: Use vendor software simulators for PLC security analysis when available

**4. Progressive Assessment Approach**:
- **Phase 1**: Passive monitoring only (zero risk)
- **Phase 2**: Read-only configuration review (minimal risk)
- **Phase 3**: Authenticated scanning during maintenance (controlled risk, City approval required)
- **Phase 4**: Active vulnerability validation (only if necessary, test environment first)

**5. Risk Mitigation Controls**:
- **Operator Presence**: City operations staff present during any active assessment activities
- **Emergency Procedures**: Immediate rollback capability, direct communication to operations center
- **Rate Limiting**: Slow, methodical scanning (not aggressive automated scans)
- **Blacklist Critical Systems**: Explicitly exclude systems from active scanning if operations determines too risky
- **Continuous Monitoring**: Watch for any process anomalies during assessment activities

**Tooling Strategy** (Combination Approach):

**Open-Source Industry Standards** (Cost-Effective, Transparent):
- **Network Analysis**: Nmap (discovery), Wireshark (protocol analysis), Zeek (traffic monitoring)
- **Vulnerability Research**: CVE databases, NVD, ICS-CERT advisories
- **Documentation**: Markdown, PlantUML, draw.io for architecture diagrams

**Commercial Platforms** (Enterprise Capabilities):
- **OT Security Specialists**: Claroty Platform, Nozomi Networks, Dragos (vendor-agnostic selection)
- **Vulnerability Scanning**: Tenable.ot, Qualys VMDR, Rapid7 with ICS modules
- **Network Security**: Palo Alto Networks (if deployed), Fortinet, or alternatives

**RESTIV Proprietary Automation**:
- **Custom SCADA Assessment Tools**: Automated configuration analysis, compliance checking scripts
- **Reporting Automation**: Automated evidence collection, compliance dashboard generation
- **Integration Tools**: Bridging multiple vendor platforms for unified analysis

**Result**: Flexible tooling approach using best-available tools (existing City systems + industry standards + proprietary automation) tailored to City's environment and budget.

---

### Week 2: Asset Inventory and Network Discovery

**Passive Network Monitoring** (Primary Technique - Zero Operational Risk)
- Deploy network TAPs or SPAN ports for passive traffic analysis (read-only, no injection)
- Monitor industrial protocols (Ethernet/IP, Modbus TCP, DNP3, OPC) to identify devices
- Identify all networked devices without active scanning or device interaction
- Map communication patterns and data flows between systems
- **Operational Impact**: None - passive observation only

**Physical Asset Inventory**
- Document all PLCs, HMIs, SCADA servers, and network infrastructure
- Record make, model, firmware version, and configuration details
- Photograph equipment installations and network connections
- Verify against City's existing asset database

**Network Topology Mapping**
- Create as-built network diagrams for each facility
- Identify network segmentation and security zones
- Document firewall locations, rules, and configurations
- Map remote access points and external connections

**Critical Asset Classification**
- Apply ISA/IEC 62443 consequence-based classification:
  - **Safety**: Impact on personnel safety if compromised
  - **Environmental**: Potential environmental damage
  - **Production**: Impact on water/wastewater service delivery
  - **Financial**: Economic impact of outage or incident
- Assign criticality levels: Critical, High, Medium, Low
- Prioritize assessment focus on highest-criticality assets

### Week 3: Vulnerability Assessment

**Configuration Review** (Non-Intrusive)
- Review PLC configurations for security settings
- Analyze HMI access controls and authentication mechanisms
- Evaluate SCADA server hardening and patch levels
- Assess network device configurations (switches, routers, firewalls)

**Controlled Vulnerability Scanning**
- Use SCADA-safe scanning tools (e.g., Nessus Industrial, Tenable OT)
- Scan during scheduled maintenance windows when possible
- Start with passive detection, escalate to active only with approval
- Focus on known vulnerabilities in identified equipment

**Authentication and Access Control Assessment**
- Review user account management practices
- Evaluate password policies and multi-factor authentication usage
- Assess role-based access control (RBAC) implementation
- Identify shared accounts and excessive privileges

**Physical Security Evaluation**
- Assess physical access controls at SCADA facilities
- Evaluate equipment room security (locks, cameras, access logs)
- Review policies for vendor and contractor access
- Identify physical security gaps (unlocked cabinets, exposed ports)

**Remote Access Security**
- Identify all remote access mechanisms (VPN, RDP, TeamViewer, etc.)
- Evaluate authentication strength and encryption protocols
- Review remote access logs and monitoring capabilities
- Assess third-party vendor remote access arrangements

### Week 4: Risk Analysis and Gap Assessment

**Threat Modeling**
- Identify relevant threat actors for municipal water/wastewater:
  - Nation-state actors (e.g., targeting critical infrastructure)
  - Cybercriminals (ransomware, data theft)
  - Insider threats (disgruntled employees, accidental misuse)
  - Hacktivists (environmental or political motivations)
- Map attack vectors and potential attack paths
- Analyze historical incidents in water/wastewater sector

**Risk Quantification**
- Apply risk scoring methodology:
  - **Likelihood**: Probability of successful exploit (1-5 scale)
  - **Impact**: Consequence severity if exploited (1-5 scale)
  - **Risk Score**: Likelihood × Impact (1-25 scale)
- Categorize risks: Critical (20-25), High (15-19), Medium (10-14), Low (1-9)
- Prioritize remediation based on risk scores and City priorities

**ISA/IEC 62443 Gap Analysis**
- Assess current state against each Foundational Requirement:
  - **FR 1**: Identification and Authentication Control
  - **FR 2**: Use Control
  - **FR 3**: System Integrity
  - **FR 4**: Data Confidentiality
  - **FR 5**: Restricted Data Flow
  - **FR 6**: Timely Response to Events
  - **FR 7**: Resource Availability
- Determine current Security Level (SL) by zone (typically SL 0-1 for legacy)
- Define target Security Level based on risk assessment (SL 2-3 typical)

**Compliance Assessment**
- Evaluate alignment with NIST SP 800-82 (ICS Security Guide)
- Review compliance with Canadian cybersecurity regulations
- Assess insurance and regulatory reporting requirements
- Identify mandatory vs. recommended improvements

**Benchmarking Against Industry Standards**
- Compare findings against peer municipal water/wastewater systems
- Reference industry reports (e.g., ICS-CERT advisories, AWWA guidance)
- Identify common vulnerabilities in similar environments
- Highlight areas where City exceeds or lags industry norms

## Assessment Deliverables

### Security Assessment Report

**Executive Summary**
- Overall security posture rating (Critical, Needs Improvement, Adequate, Strong)
- Top 10 critical findings requiring immediate attention
- High-level risk summary with quantified exposure
- Investment priorities and recommended next steps

**Detailed Findings**
- Complete asset inventory with criticality classifications
- Network topology diagrams with security zone annotations
- Vulnerability catalog with risk scores and remediation guidance
- Gap analysis against ISA/IEC 62443 requirements
- Current vs. target Security Level assessment by zone

**Risk Analysis**
- Threat modeling results and attack scenario analysis
- Quantified risk register with likelihood and impact scoring
- Prioritization matrix for remediation planning
- Cost-benefit analysis for top-priority mitigations

**Appendices**
- Raw vulnerability scan results (sanitized for sensitivity)
- Configuration review findings by system
- Network traffic analysis summaries
- Industry benchmark comparisons

## Non-Disruptive Assessment Principles

Our methodology prioritizes operational continuity:

✅ **Passive First**: Use passive monitoring before active scanning
✅ **Scheduled Windows**: Coordinate intrusive activities during maintenance windows
✅ **Incremental Approach**: Test on non-critical systems before production assets
✅ **Rollback Plans**: Establish recovery procedures before any configuration changes
✅ **Stakeholder Communication**: Provide advance notice and real-time updates
✅ **Safety Priority**: Halt assessment activities if any operational impact detected

## Quality Assurance

- **Peer Review**: All findings reviewed by senior cybersecurity engineer
- **Validation**: Vulnerability findings validated through multiple sources
- **False Positive Elimination**: Thorough analysis to remove assessment artifacts
- **City Review**: Draft findings reviewed with City staff before finalization
- **Accuracy Verification**: Technical findings validated against actual configurations

## Team Qualifications

Our assessment team includes:

- **GICSP (Global Industrial Cyber Security Professional)** certified engineers
- **GRID (GIAC Response and Industrial Defense)** incident response specialists
- **ISA/IEC 62443 Cybersecurity Expert** certification holders
- Water/wastewater SCADA operational experience
- Municipal infrastructure cybersecurity expertise

---

*This assessment phase establishes the factual foundation for all subsequent cybersecurity strategy development, ensuring recommendations are grounded in actual risk and aligned with City operational realities.*
