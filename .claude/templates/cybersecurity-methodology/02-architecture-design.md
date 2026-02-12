# Phase 2: Security Architecture Design

> Network Segmentation and Defense-in-Depth Strategy
> Timeline: Weeks 5-8
> RFP #2025-36 - City of Camrose

## Objective

Design a comprehensive security architecture for the City of Camrose's SCADA infrastructure based on ISA/IEC 62443 zone and conduit model, implementing defense-in-depth principles to protect critical water and wastewater operations while enabling necessary operational connectivity.

## Architecture Framework

### ISA/IEC 62443-3-2: Security Risk Assessment

Our architecture design follows ISA/IEC 62443-3-2 (Security Risk Assessment for System Design):

- **Zone Definition**: Logical groupings of assets with similar security requirements
- **Conduit Specification**: Secure communication channels between zones
- **Security Level Assignment**: Risk-appropriate security controls by zone
- **Defense-in-Depth**: Multiple layers of security controls

### Purdue Model Adaptation for Municipal SCADA

We adapt the Purdue Enterprise Reference Architecture for municipal water/wastewater:

- **Level 0**: Field Devices (sensors, actuators, instruments)
- **Level 1**: Basic Control (PLCs, RTUs, process controllers)
- **Level 2**: Supervisory Control (SCADA servers, HMIs, historians)
- **Level 3**: Operations Management (MES, asset management, work orders)
- **Level 4**: Business Systems (ERP, finance, email, internet)
- **DMZ**: Demilitarized zones for secure data exchange

## Week 5: Zone Definition and Classification

### Security Zone Identification

**Critical Process Zones (Highest Security)**
- **WTP Process Control Zone**: Water treatment PLC and control systems
- **WWTP Process Control Zone**: Wastewater treatment PLC and control systems
- **Critical Lift Station Zone**: High-priority lift stations (HLPS2, HLPS3)
- **Primary Booster Zone**: Critical water pressure systems

Security Level Target: **SL 2-3** (Protection against intentional violation using simple means with low resources, skills, and motivation)

**Standard Process Zones (Moderate Security)**
- **Standard Lift Station Zone**: Lower-priority lift stations
- **Secondary Booster Zone**: Redundant pressure systems
- **Stormwater Management Zone**: Storm pond control systems
- **Metering and Monitoring Zone**: Flow measurement systems

Security Level Target: **SL 1-2** (Protection against casual or coincidental violation)

**Supervisory Zones (High Security)**
- **SCADA Server Zone**: HMI servers, historians, SCADA applications
- **Engineering Workstation Zone**: Programming and configuration systems
- **Monitoring and Diagnostics Zone**: Security monitoring, logging, analytics

Security Level Target: **SL 2** (Secure data aggregation and monitoring)

**Support Zones (Moderate-High Security)**
- **Operations IT Zone**: Work order systems, asset management
- **Remote Access Zone**: VPN termination and secure remote connectivity
- **Vendor Access Zone**: Isolated environment for third-party support

Security Level Target: **SL 1-2** with enhanced monitoring

**Business Network (Standard IT Security)**
- **Corporate IT Zone**: Email, file servers, internet access
- **Guest Network**: Public WiFi, visitor access (completely isolated)

Security Level Target: **Standard IT controls** (no direct SCADA connectivity)

### Zone Characteristics Documentation

For each zone, document:

- **Assets Included**: Specific devices and systems within zone boundary
- **Operational Purpose**: Business function and criticality justification
- **Security Level**: Target SL based on risk assessment (from Phase 1)
- **Access Requirements**: Who/what needs access and for what purpose
- **Communication Needs**: Required data flows in/out of zone
- **Compliance Requirements**: Regulatory or operational mandates

## Week 6: Conduit Design and Network Segmentation

### Conduit Definition

**Conduit**: Secure communication channel between zones with specific security controls

**High-Security Conduits** (Between Critical Process Zones)
- **Control**: Unidirectional data diodes or industrial firewalls
- **Protocols**: Ethernet/IP, Modbus TCP (explicitly allowed only)
- **Monitoring**: Deep packet inspection and protocol anomaly detection
- **Encryption**: IPsec or MACsec for confidentiality

**Standard Conduits** (Process to Supervisory)
- **Control**: Industrial firewalls with application-aware rules
- **Protocols**: OPC-UA, industrial Ethernet protocols
- **Monitoring**: Traffic logging and baseline deviation detection
- **Encryption**: TLS for OPC-UA, encrypted VPN tunnels

**Restricted Conduits** (SCADA to Corporate IT)
- **Control**: Next-generation firewall with IPS
- **Protocols**: HTTPS only (read-only data export)
- **Monitoring**: Full packet capture and threat intelligence correlation
- **Encryption**: Mandatory TLS 1.3 with certificate validation

**External Conduits** (Remote Access)
- **Control**: VPN gateway with multi-factor authentication
- **Protocols**: Encrypted VPN only (no direct access)
- **Monitoring**: Session recording and behavioral analytics
- **Encryption**: AES-256 VPN with certificate-based authentication

### VLAN Design

**Physical Network Segregation**
- Dedicated fiber optic rings for critical process zones
- Separate copper/fiber infrastructure for OT vs. IT networks
- Air-gapped networks for highest security zones (where feasible)

**Logical Segmentation via VLANs**
- **VLAN 10-19**: Critical process control (WTP, WWTP primary systems)
- **VLAN 20-29**: Standard process control (lift stations, boosters)
- **VLAN 30-39**: SCADA supervisory systems
- **VLAN 40-49**: Engineering and maintenance
- **VLAN 50-59**: Remote access and vendor support
- **VLAN 100+**: Corporate IT (completely separate infrastructure)

**VLAN Security Controls**
- Private VLANs (PVLANs) for device isolation within zones
- 802.1X port-based authentication for network access control
- DHCP snooping and dynamic ARP inspection
- VLAN access control lists (VACLs) at Layer 2

## Week 7: Firewall Architecture and DMZ Design

### Industrial Firewall Deployment

**Perimeter Firewalls** (Network Boundary Protection)
- Separate OT network from corporate IT network
- Protect SCADA infrastructure from internet threats
- Enforce zone-to-zone access policies
- Deployment: Redundant firewall pairs for high availability

**Zone Firewalls** (Internal Segmentation)
- Separate critical process zones from supervisory zones
- Control east-west traffic between zones
- Enforce least-privilege access policies
- Deployment: Dedicated firewalls for each critical zone boundary

**Application Firewalls** (Protocol-Level Control)
- Deep packet inspection for industrial protocols
- Validate protocol conformance and detect anomalies
- Block unauthorized commands and configuration changes
- Examples: Claroty, Nozomi Networks, Fortinet FortiGate ICS

### Firewall Rule Development Principles

**Default Deny Posture**
- All traffic blocked by default
- Explicitly permit only required communications
- Document business justification for each rule
- Regular review and cleanup of unused rules

**Least Privilege Access**
- Permit minimum necessary protocols and ports
- Restrict source/destination to specific IP addresses
- Time-based rules for maintenance windows
- Role-based rules for different user types

**Logging and Monitoring**
- Log all permitted and denied traffic
- Alert on anomalous patterns or policy violations
- Integrate with SIEM for correlation and analysis
- Retain logs per regulatory requirements (minimum 90 days)

### DMZ Architecture

**OT/IT DMZ** (Data Exchange Zone)
- **Purpose**: Secure unidirectional data flow from SCADA to business systems
- **Components**: Data historians, reporting servers, API gateways
- **Security**: Dual firewalls (SCADA-facing and IT-facing)
- **Data Flow**: Read-only data export to business intelligence systems

**Remote Access DMZ** (Vendor and Remote Worker Access)
- **Purpose**: Isolate remote access from production SCADA systems
- **Components**: Jump servers, virtual desktop infrastructure (VDI)
- **Security**: Multi-factor authentication, session recording
- **Access Control**: Time-limited access with approval workflow

**Internet DMZ** (External Connectivity)
- **Purpose**: Secure external services (patches, updates, cloud monitoring)
- **Components**: Proxy servers, update repositories
- **Security**: Outbound-only connections, malware scanning
- **Isolation**: No direct connectivity to SCADA operational zones

## Week 8: Defense-in-Depth Strategy

### Layer 1: Physical Security

- Equipment room access control (badge readers, biometric)
- CCTV monitoring of SCADA facilities
- Intrusion detection systems (doors, windows, cabinets)
- Visitor escort policies and temporary access badges
- Environmental monitoring (temperature, humidity, water intrusion)

### Layer 2: Network Security

- **Segmentation**: Zone and conduit architecture (as designed above)
- **Access Control**: 802.1X, MAC address filtering, port security
- **Intrusion Detection**: Industrial IDS/IPS (Nozomi, Claroty, Dragos)
- **Traffic Analysis**: Baseline behavioral monitoring and anomaly detection
- **Encryption**: MACsec for Layer 2, IPsec/TLS for Layer 3+

### Layer 3: Host Security

**Endpoint Protection**
- Antivirus/anti-malware (SCADA-compatible, tested thoroughly)
- Application whitelisting (only approved applications can execute)
- Host-based firewalls on workstations and servers
- USB port control and removable media restrictions
- Automated patching with SCADA-safe rollout procedures

**System Hardening**
- Disable unnecessary services and protocols
- Remove default accounts and change default passwords
- Enable audit logging for security events
- Configure secure boot and UEFI settings
- Apply vendor security benchmarks (CIS, DISA STIGs)

### Layer 4: Application Security

**SCADA Application Security**
- Role-based access control (RBAC) with least privilege
- Multi-factor authentication (MFA) for all SCADA access
- Session timeouts and automatic logoff
- Secure credential storage (no plaintext passwords)
- Code signing for PLC programs and HMI configurations

**Database Security**
- Encryption at rest for historian and configuration databases
- Encrypted connections (TLS) for database access
- Parameterized queries to prevent SQL injection
- Regular database backups with offsite storage
- Access auditing and suspicious query detection

### Layer 5: Data Security

**Data Classification**
- **Critical**: Process control data, safety system configurations
- **Sensitive**: Network diagrams, user credentials, operational data
- **Internal**: Maintenance logs, historical trends
- **Public**: General facility information

**Data Protection Measures**
- Encryption in transit (TLS 1.3 for all remote communications)
- Encryption at rest (AES-256 for databases and file storage)
- Data loss prevention (DLP) for sensitive information
- Secure data destruction for decommissioned systems
- Backup encryption and offsite storage

### Layer 6: Monitoring and Response

**Security Monitoring**
- SIEM (Security Information and Event Management) integration
- 24/7 security operations center (SOC) monitoring (if available)
- Automated alert generation for security events
- Threat intelligence integration (ICS-CERT advisories)
- Regular security posture reporting

**Incident Response**
- Documented incident response plan specific to SCADA
- Defined escalation procedures and contact lists
- Tabletop exercises and incident simulation drills
- Forensic readiness (logging, evidence preservation)
- Communication protocols (internal, regulatory, public)

## Architecture Deliverables

### Network Architecture Diagrams

**Logical Network Diagram**
- Zone and conduit architecture with security level annotations
- Firewall placements and DMZ boundaries
- VLAN assignments and network segmentation
- Protocol flows and access control points

**Physical Network Diagram**
- Fiber optic and copper infrastructure
- Switch and router placements
- Redundancy and failover paths
- Geographic distribution across facilities

**Data Flow Diagrams**
- OT to IT data flows (read-only reporting)
- Remote access pathways and authentication points
- External connectivity (internet, cloud services)
- Backup and disaster recovery data flows

### Security Architecture Documentation

**Zone and Conduit Matrix**
- Comprehensive listing of all zones with characteristics
- Conduit definitions with security controls
- Security level assignments with justification
- Asset-to-zone mapping

**Firewall Rule Set Design**
- Complete firewall policy by zone boundary
- Source/destination IP addresses and port ranges
- Permitted protocols with business justification
- Logging and monitoring requirements

**Access Control Matrix**
- Role definitions (operator, engineer, administrator, vendor)
- Permission assignments by role and zone
- Authentication requirements (password, MFA, certificate)
- Access review and recertification procedures

**Technology Recommendations**
- Industrial firewall vendor and model recommendations
- SIEM and security monitoring platform options
- IDS/IPS solutions for SCADA environments
- VPN and remote access technologies
- Estimated costs by component

## Design Validation

- **ISA/IEC 62443-3-2 Compliance**: Architecture reviewed against standard
- **Operational Feasibility**: Validation with City operations staff
- **Performance Impact**: Assessment of latency and throughput requirements
- **Cost-Benefit Analysis**: Security improvement vs. implementation cost
- **Risk Reduction**: Quantified impact on risk scores from Phase 1

---

*This architecture design provides a comprehensive, defense-in-depth security framework aligned with ISA/IEC 62443 standards and practical municipal SCADA operational requirements.*
