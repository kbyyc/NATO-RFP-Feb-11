# CORPORATE EXPERIENCE REFERENCE (CER)

## RFP-CO-424296-CSDM --- Lot 1: Cyber Security Capability Delivery
## Category 4: Cloud Security

> **NATO UNCLASSIFIED**

---

## Category for the Corporate Experience Reference

This CER relates to **SOW Section 3.4 --- Category 4: Cloud Security**.

---

## Reference Information

| Field | Details |
|-------|---------|
| **Agency, Company, or Organization** | [YOUR_CLIENT_ORGANIZATION_NAME_AND_ADDRESS] |
| **Point of Contact (POC) Name** | [YOUR_POC_NAME] |
| **Official Title** | [YOUR_POC_TITLE] |
| **E-Mail Address** | [YOUR_POC_EMAIL] |
| **Phone Number** | [YOUR_POC_PHONE] |
| **Contract Title** | [YOUR_CONTRACT_TITLE] |
| **Contract or Reference Number** | [YOUR_CONTRACT_NUMBER] |
| **Contract Period of Performance** | [YOUR_POP_START] -- [YOUR_POP_END] |
| **Contract Value** | [YOUR_CONTRACT_VALUE] |
| **Primary Work Location** | [YOUR_COUNTRY, PROVINCE_OR_STATE, CITY] |

*Additional work locations may be provided in Section 2.*

> **Note:** When submitted, this document must not exceed two (2) pages (excluding the tables above).

---

## 1. Referenced Contract Summary

[YOUR_COMPANY_NAME] was engaged by [YOUR_CLIENT_ORGANIZATION_NAME] under contract [YOUR_CONTRACT_NUMBER] to design, implement, and operate a comprehensive cloud security programme across the client's hybrid and multi-cloud environment. The contract scope encompassed the full lifecycle of cloud security services---from initial discovery and architecture assessment through implementation of security controls and into sustained operational monitoring---covering Infrastructure as a Service (IaaS), Platform as a Service (PaaS), and Software as a Service (SaaS) deployments. The programme addressed [YOUR_CLIENT_ORGANIZATION_NAME]'s requirement to secure [DESCRIBE_CLOUD_ESTATE_SIZE, e.g., "over 200 cloud workloads spanning AWS, Azure, and private cloud infrastructure"] while achieving compliance with international security standards. The contract was executed from [YOUR_POP_START] to [YOUR_POP_END], with a total value of [YOUR_CONTRACT_VALUE].

---

## 2. Technical and Management Relevance to Proposed Effort

### Relevance to Cloud Security Category Scope

**Cloud Security Architectures (SOW 0087).** [YOUR_COMPANY_NAME] designed and delivered cloud security reference architectures tailored to each service model within the client's environment. For IaaS workloads hosted on [CLOUD_PROVIDER_1, e.g., "AWS EC2 and Azure Virtual Machines"], we implemented network micro-segmentation, host-based intrusion detection, and secure image pipelines. For PaaS services, including [EXAMPLES, e.g., "Azure App Services and AWS Lambda"], we established serverless security guardrails and API gateway protections. SaaS security controls were deployed for [EXAMPLES, e.g., "Microsoft 365 and Salesforce"], incorporating Cloud Access Security Broker (CASB) policies to enforce data loss prevention and shadow IT governance.

**Advanced Security Measures (SOW 0088).** Our team deployed a defence-in-depth strategy across the entire cloud estate, integrating Web Application Firewalls (WAF), container security scanning for [PLATFORM, e.g., "Kubernetes clusters"], runtime application self-protection (RASP), and infrastructure-as-code security scanning using tools such as [TOOLS, e.g., "Checkov and Terraform Sentinel policies"]. These measures ensured that cloud infrastructures, applications, and data were continuously protected against evolving threats including misconfigurations, lateral movement, and supply chain attacks.

**Threat Detection and Response (SOW 0089).** We implemented cloud-native threat detection capabilities using [TOOLS, e.g., "AWS GuardDuty, Azure Defender for Cloud, and custom detection rules within the client's SIEM"]. Real-time alerting was configured for suspicious API calls, anomalous network flows, and privilege escalation attempts. Our team developed cloud-specific incident response playbooks and automated containment workflows through [SOAR_PLATFORM, e.g., "a SOAR platform"], reducing mean time to respond (MTTR) to cloud security incidents by [METRIC, e.g., "65%"].

**Compliance Standards and Frameworks (SOW 0090).** The programme was executed against a rigorous compliance framework aligned with ISO 27001, SOC 2 Type II, and GDPR requirements. We conducted comprehensive gap analyses, developed remediation roadmaps, and implemented continuous compliance monitoring using [TOOL, e.g., "cloud-native compliance dashboards and automated policy-as-code checks"]. [YOUR_COMPANY_NAME] supported the client through [OUTCOME, e.g., "successful ISO 27001 recertification and SOC 2 Type II attestation"] during the contract period.

**Identity and Access Management (SOW 0091).** We deployed a cloud IAM framework encompassing multi-factor authentication (MFA) enforcement across all cloud consoles and programmatic access, role-based access controls (RBAC) aligned to the principle of least privilege, and just-in-time privileged access for administrative operations. Conditional access policies were configured based on device compliance, location, and risk signals. Service account governance was strengthened through automated credential rotation and access reviews using [TOOL, e.g., "Azure AD Privileged Identity Management and AWS IAM Access Analyzer"].

**Hybrid Cloud Integration (SOW 0092).** The client maintained significant on-premises infrastructure alongside cloud services, requiring seamless hybrid security management. [YOUR_COMPANY_NAME] integrated on-premises security event sources with cloud-native logging through a unified SIEM, established secure hybrid connectivity via [METHOD, e.g., "site-to-site VPN and ExpressRoute/Direct Connect"], and implemented consistent identity federation between on-premises Active Directory and cloud identity providers. This ensured a single security policy plane across both environments.

**Continuous Monitoring and Logging (SOW 0093).** We architected a centralized logging and monitoring solution aggregating telemetry from [NUMBER, e.g., "all cloud accounts, subscriptions, and on-premises sources"] into a unified analytics platform. Log sources included cloud control plane logs, data plane telemetry, application logs, and network flow data. Anomaly detection models were deployed to identify deviations from baseline behaviour, and automated alert triage reduced noise by [METRIC, e.g., "over 70%"], enabling the security operations team to focus on validated threats.

**Encryption and Data Protection (SOW 0094).** [YOUR_COMPANY_NAME] implemented end-to-end encryption controls across the cloud estate, including encryption at rest using [METHOD, e.g., "customer-managed keys (CMK) with HSM-backed key vaults"], encryption in transit via TLS 1.2+ enforcement, and encryption in use for sensitive workloads. Data classification policies were applied to cloud storage services, and automated Data Loss Prevention (DLP) controls prevented unauthorized exfiltration of sensitive data across cloud boundaries.

### Phased Delivery Approach

**Phase 1 --- Discovery and Planning (SOW 2.3.1).** The engagement began with a [DURATION, e.g., "12-week"] Discovery phase comprising a cloud security posture assessment across all environments, a compliance gap analysis against ISO 27001 and SOC 2 requirements, and a detailed risk assessment identifying [NUMBER, e.g., "147"] security findings across [NUMBER, e.g., "12 risk categories"]. Deliverables included a Cloud Security Architecture document, a Requirements Traceability Matrix (RTM), a prioritised remediation roadmap, and a high-level Implementation Plan (IMPLP). Lessons learned from prior cloud migrations informed the risk-based prioritisation approach.

**Phase 2 --- Implementation (SOW 2.3.2).** Implementation was executed across [NUMBER, e.g., "three"] incremental releases, each delivering a defined set of security capabilities aligned with the High-Level Objectives (HLOs). Release 1 focused on IAM hardening and encryption controls; Release 2 delivered threat detection, CASB, and monitoring capabilities; Release 3 completed hybrid integration and compliance automation. Each release followed a structured methodology including solution design, configuration, testing, and acceptance. Risk management was embedded throughout, with weekly risk reviews and a maintained risk register.

**Phase 3 --- Operations (SOW 2.3.3).** Following successful implementation, [YOUR_COMPANY_NAME] transitioned into an operational support phase delivering continuous security monitoring, quarterly compliance reporting, ongoing threat detection tuning, and incident response support under a defined Service Delivery Management Plan (SDMP). Operational KPIs included [EXAMPLES, e.g., "99.9% monitoring availability, MTTR under 30 minutes for critical alerts, and zero compliance audit findings during the operations period"].

### Outcomes and Quality

The programme delivered measurable security improvements across the client's cloud environment: [OUTCOME_1, e.g., "cloud security posture score improved from 42% to 94% as measured by the Cloud Security Posture Management (CSPM) tool"]; [OUTCOME_2, e.g., "zero critical or high-severity findings during the subsequent external audit"]; [OUTCOME_3, e.g., "mean time to detect (MTTD) cloud threats reduced from 48 hours to under 15 minutes"]; and [OUTCOME_4, e.g., "successful attainment of ISO 27001 certification for the cloud environment within 8 months of project initiation"]. The client has provided the referenced Point of Contact to confirm the quality and scope of work delivered.
