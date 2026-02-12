# CORPORATE EXPERIENCE REFERENCE (CER)

## RFP-CO-424296-CSDM — Lot 1: Cyber Security Capability Delivery
## Category 5: Threat Detection and Analytics Platform

> **NATO UNCLASSIFIED**

---

## Category for the Corporate Experience Reference

This CER relates to **SOW Section 3.5 — Category 5: Threat Detection and Analytics Platform**.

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
| **Contract Period of Performance** | [YOUR_POP_START] – [YOUR_POP_END] |
| **Contract Value** | [YOUR_CONTRACT_VALUE] |
| **Primary Work Location** | [YOUR_COUNTRY, PROVINCE/STATE, CITY] |

*Additional work locations may be provided in Section 2.*

> **Note:** When submitted, this document must not exceed two (2) pages.

---

## 1. Referenced Contract Summary

[YOUR_COMPANY_NAME] served as prime contractor to [YOUR_CLIENT_ORGANIZATION_NAME], a [GOVERNMENT/MILITARY/INTERNATIONAL_ORGANIZATION] entity, under the [YOUR_CONTRACT_TITLE] contract ([YOUR_CONTRACT_NUMBER]). The scope of work encompassed the design, deployment, and operational management of an enterprise-wide threat detection and analytics platform spanning [NUMBER_OF_SITES] sites and ingesting telemetry from approximately [NUMBER_OF_DATA_SOURCES] data sources across on-premises, hybrid-cloud, and remote environments. The contract objective was to deliver a unified, intelligence-driven security monitoring capability integrating SIEM, XDR, and SOAR technologies to achieve continuous threat detection, automated response, and forensic investigation readiness across the enterprise. The project was completed on schedule and within budget, achieving full operational capability in [MONTH_YEAR].

---

## 2. Technical and Management Relevance to Proposed Effort

### Relevance to Threat Detection and Analytics Category Scope

**SIEM Systems Including Extended SIEM (xSIEM).** Under this contract, [YOUR_COMPANY_NAME] deployed an enterprise SIEM platform aggregating and normalizing security event data from [NUMBER_OF_DATA_SOURCES] sources, including network devices, endpoints, servers, cloud workloads, identity systems, and application logs across [NUMBER_OF_SITES] geographically distributed sites. The architecture incorporated Extended SIEM (xSIEM) capabilities, including advanced contextual analytics that correlated user behaviour, asset criticality, and threat intelligence context against incoming events. Machine learning models were integrated directly within the SIEM pipeline to perform entity-based risk scoring and automated anomaly detection, reducing manual triage burden. The platform supported a hybrid-cloud deployment model with on-premises log collectors forwarding to a centralized analytics tier hosted in [ON-PREMISES/HYBRID_CLOUD_ENVIRONMENT], enabling unified visibility regardless of data origin.

**Extended Detection and Response (XDR) and Integration Capabilities.** [YOUR_COMPANY_NAME] implemented an XDR layer providing unified, cross-layered detection and correlation across endpoint, network, email, and cloud telemetry streams. The XDR solution ingested alerts and raw telemetry from the client's endpoint detection and response (EDR) agents, network detection and response (NDR) sensors, cloud security posture management (CSPM) tools, and email security gateways, correlating disparate signals into consolidated incident narratives. This integration with endpoint and network security systems enabled analysts to pivot seamlessly between alert context, endpoint forensic detail, and network packet-level evidence within a single investigation workspace, significantly reducing alert fatigue and simplifying threat investigation workflows.

**Security Orchestration, Automation, and Response (SOAR) and Automated Alerting.** [YOUR_COMPANY_NAME] deployed a SOAR platform tightly integrated with the SIEM and XDR layers. The team developed [NUMBER_OF_PLAYBOOKS] automated response playbooks addressing the client's most frequent and highest-impact incident types, including phishing triage and containment, malware isolation, brute-force lockout escalation, and suspicious lateral movement response. Automated alerting mechanisms were configured with severity-based routing, on-call escalation, and bidirectional ticketing integration. These playbooks reduced incident response times by automating initial containment actions, enrichment queries to threat intelligence platforms, and notification workflows, enabling the security operations team to focus on complex investigations rather than repetitive triage tasks.

**Real-Time Monitoring, Analysis, and Centralized Dashboards.** The solution delivered continuous, 24/7 surveillance of network and system activities through a combination of real-time streaming analytics and scheduled correlation rules. [YOUR_COMPANY_NAME] designed and deployed centralized dashboards providing executive, operational, and analyst-tier visibility into the organization's security posture. Dashboards displayed real-time alert queues, trending attack patterns, asset risk heatmaps, mean-time-to-detect and mean-time-to-respond metrics, and compliance status indicators. Rapid incident response was facilitated through one-click drill-down from dashboard visualizations to underlying event data and automated playbook invocation directly from the alert management interface.

**Advanced Analytics and Machine Learning.** [YOUR_COMPANY_NAME] developed and tuned [NUMBER] machine learning use cases, including user and entity behaviour analytics (UEBA) for insider threat detection, anomalous authentication pattern recognition, DNS exfiltration detection, and beaconing identification. Models were trained on [DURATION] of baseline telemetry and continuously refined through analyst feedback loops. The analytics layer operated in parallel with deterministic correlation rules, ensuring both known-signature and novel-pattern threats were addressed, and produced risk-scored alerts that prioritized analyst attention toward the highest-confidence, highest-impact events.

**Threat Intelligence Integration.** The platform integrated [NUMBER] commercial and open-source threat intelligence feeds, including indicators of compromise (IOCs), tactics-techniques-and-procedures (TTPs) mapped to the MITRE ATT&CK framework, and sector-specific advisories. Automated enrichment pipelines cross-referenced every incoming alert against current intelligence, appending contextual threat data to accelerate analyst decision-making and ensure the client remained informed about emerging threats and vulnerabilities relevant to their operational environment.

**Forensic Analysis and Investigation.** [YOUR_COMPANY_NAME] configured the platform with long-term indexed log retention of [RETENTION_PERIOD] and rapid search capabilities supporting detailed post-incident forensic examination. Forensic investigation workflows were built into the SOAR platform, enabling structured evidence collection, timeline reconstruction, and root-cause analysis. The solution supported compliance and audit requirements by maintaining chain-of-custody metadata for all forensic artefacts and generating standardized incident investigation reports.

### Phased Delivery Approach

**Phase 1 — Discovery and Planning:** [YOUR_COMPANY_NAME] conducted a [DURATION] discovery engagement encompassing stakeholder interviews, technical workshops, and a comprehensive assessment of the client's existing monitoring infrastructure, data source inventory, and detection coverage gaps. The team mapped [NUMBER_OF_DATA_SOURCES] candidate data sources against the MITRE ATT&CK framework to identify detection blind spots, developed a prioritized use case catalogue of [NUMBER] detection rules and analytics models, and produced a risk-informed implementation roadmap. Deliverables included a Discovery Report with current-state findings, a Solution Architecture Document, an Implementation Plan detailing phased rollout across sites, and an Incremental Development Plan for iterative capability delivery. All deliverables were reviewed and approved by the client prior to Phase 2 commencement.

**Phase 2 — Implementation:** Execution followed an incremental delivery model across [NUMBER] release cycles spanning [DURATION]. The first increment established core SIEM infrastructure, log collection, and foundational correlation rules. Subsequent increments delivered XDR integration, SOAR playbook deployment, machine learning model training and tuning, threat intelligence feed onboarding, dashboard development, and forensic investigation workflow enablement. [YOUR_COMPANY_NAME] maintained a formal Configuration Management Plan and Master Test Plan, conducted Provisional and Final System Acceptance testing for each increment, and managed [NUMBER] change requests through a disciplined change control process. Risk management included weekly status reporting, a risk and issue register, and proactive stakeholder communication at each milestone.

**Phase 3 — Operations:** Following system acceptance, [YOUR_COMPANY_NAME] delivered [DURATION] of managed security operations including 24/7 monitoring, proactive threat hunting, continuous detection rule tuning, and monthly reporting. The operations phase was governed by an approved Service Delivery Management Plan with defined service levels for alert triage response time, escalation timelines, and reporting cadence. Continuous optimization activities included quarterly detection coverage reviews, false positive reduction campaigns, machine learning model retraining, and performance tuning of the analytics infrastructure. Knowledge transfer was executed through a formal plan comprising [NUMBER] hours of training for the client's security operations and incident response staff.

### Outcomes and Quality

The engagement achieved measurable results: mean-time-to-detect (MTTD) was reduced from [PREVIOUS_MTTD] to [NEW_MTTD], mean-time-to-respond (MTTR) decreased from [PREVIOUS_MTTR] to [NEW_MTTR], and overall detection coverage expanded from [PREVIOUS_PERCENTAGE]% to [NEW_PERCENTAGE]% of MITRE ATT&CK techniques relevant to the client's threat profile. Automated playbooks handled [PERCENTAGE]% of initial incident triage actions without analyst intervention, and false positive rates were reduced by [PERCENTAGE]% through iterative tuning. The platform processed [NUMBER] events per second at peak load with [AVAILABILITY_PERCENTAGE]% availability. The client's POC, [YOUR_POC_NAME], can confirm the quality of performance and relevance of this experience to the Threat Detection and Analytics Platform scope described in SOW Section 3.5.
