---
title: "Organizational Capabilities Template"
lastUpdated: "2026-02-11T21:07:24.000Z"
documentType: "document"
authorityLevel: "operational"
version: "1.0.0"
createdBy: "claude-code"
status: "draft"
workingDirectory: "~/GitHub/rfp-toolkit"
keywords: ["github", "rfp", "toolkit", "claude", "organization", "capabilities", "deployment"]
category: "reference"
audience: ["developer", "architect", "operations"]
reviewSchedule: "annually"
stability: "stable"
layer: "L0-strategic"
---
# Organizational Capabilities Template

> **Purpose**: Data source for win-theme-generator.py
> **Instructions**: Copy this template to your RFP project and populate with YOUR organization's actual capabilities

---

## Technical Capabilities

List your organization's technical capabilities with specific differentiators:

```yaml
technical_capabilities:
  - name: "Multi-Category Security Expertise"
    description: "Comprehensive capabilities across ICAM, endpoint protection, network security, cloud security, threat detection, vulnerability management, digital forensics"
    differentiators:
      - "8+ years experience in each security category"
      - "Integrated security operations center (SOC)"
      - "Certified security professionals (CISSP, CEH, CISM)"
      - "ISO 27001 certified operations"

  - name: "NATO Compliance & Clearance"
    description: "Established processes for NATO security clearances and RESTRICTED information handling"
    differentiators:
      - "Active NATO SECRET clearances for key personnel"
      - "Experience with NCI Agency contracting (3 prior contracts)"
      - "NATO INFOSEC accreditation"
      - "NIAP-certified security implementations"

  - name: "Enterprise Cloud Security"
    description: "Multi-cloud security architecture and implementation"
    differentiators:
      - "Azure/AWS/GCP security implementations"
      - "Zero-trust architecture deployments"
      - "Cloud-native SIEM integration"
      - "FedRAMP compliance experience"

  - name: "Threat Intelligence & Analytics"
    description: "Advanced threat detection using AI/ML and behavioral analysis"
    differentiators:
      - "Proprietary threat intelligence feeds"
      - "Machine learning-based anomaly detection"
      - "Real-time correlation across 10,000+ endpoints"
      - "99.7% threat detection accuracy (validated)"

  - name: "Professional Security Services"
    description: "Comprehensive security consulting, assessment, and managed services"
    differentiators:
      - "24/7/365 SOC operations"
      - "Average 15-minute incident response time"
      - "Quarterly security assessments included"
      - "Executive-level reporting and risk dashboards"
```

---

## Past Performance References

Document recent, relevant projects (Corporate Experience References):

```yaml
past_performance:
  - project: "Allied Command Operations Cyber Defense"
    client: "NATO ACO"
    year: 2023
    contract_value: "$2.5M USD"
    categories: ["ICAM", "Threat Detection", "Professional Services"]
    performance_rating: "Excellent (5/5)"
    key_achievements:
      - "Reduced authentication time by 70%"
      - "Detected 15 advanced persistent threats (APTs)"
      - "Zero security incidents during 24-month period"

  - project: "Multi-Domain Security Operations"
    client: "US Department of Defense"
    year: 2022-2024
    contract_value: "$8M USD"
    categories: ["Endpoint Protection", "Network Security", "Vulnerability Management"]
    performance_rating: "Outstanding"
    key_achievements:
      - "Protected 50,000+ endpoints across 200 locations"
      - "Automated 80% of vulnerability remediation"
      - "Achieved ATO (Authority to Operate) in 6 months"

  - project: "Enterprise Security Modernization"
    client: "Fortune 500 Financial Institution"
    year: 2023-2024
    contract_value: "$5M USD"
    categories: ["Cloud Security", "ICAM", "Digital Forensics"]
    performance_rating: "Exceptional"
    key_achievements:
      - "Zero-trust architecture for 10,000 users"
      - "99.99% uptime during migration"
      - "Forensics platform reduced investigation time by 65%"
```

---

## Certifications & Compliance

List organizational certifications and compliance frameworks:

```yaml
certifications:
  - name: "ISO 27001"
    description: "Information Security Management System"
    valid_until: "2026-12-31"

  - name: "SOC 2 Type II"
    description: "Service Organization Control"
    valid_until: "2026-06-30"

  - name: "NATO INFOSEC"
    description: "NATO Information Security Accreditation"
    valid_until: "2027-03-15"

  - name: "FedRAMP Moderate"
    description: "Federal Risk and Authorization Management Program"
    status: "In Process (expected Q2 2026)"

  - name: "CMMC Level 2"
    description: "Cybersecurity Maturity Model Certification"
    valid_until: "2026-09-01"
```

---

## Key Personnel Qualifications

Highlight specialized expertise of your team:

```yaml
key_personnel:
  - role: "Chief Information Security Officer (CISO)"
    certifications: ["CISSP", "CISM", "CISA"]
    years_experience: 20
    relevant_experience:
      - "Former NATO INFOSEC auditor"
      - "Led 50+ security implementations"

  - role: "Security Architect"
    certifications: ["CISSP", "CCSP", "AWS Security Specialty"]
    years_experience: 15
    relevant_experience:
      - "Designed zero-trust architectures for 10+ organizations"
      - "NATO SECRET clearance holder"

  - role: "Threat Intelligence Lead"
    certifications: ["GCTI", "GIAC GREM"]
    years_experience: 12
    relevant_experience:
      - "Published 30+ threat intelligence reports"
      - "Identified APT groups targeting NATO infrastructure"
```

---

## Infrastructure & Tools

Document your technical infrastructure and tooling:

```yaml
infrastructure:
  soc_operations:
    description: "24/7 Security Operations Center"
    capabilities:
      - "Real-time monitoring of 100,000+ endpoints"
      - "15-minute average incident response time"
      - "Quarterly tabletop exercises"

  threat_intelligence:
    description: "Proprietary threat intelligence platform"
    capabilities:
      - "Integration with 20+ commercial threat feeds"
      - "Custom indicators of compromise (IOCs) from NATO incidents"
      - "Automated threat hunting workflows"

  forensics_lab:
    description: "Digital forensics and incident response lab"
    capabilities:
      - "ISO 17025 accredited forensics processes"
      - "Mobile, cloud, and OT forensics capabilities"
      - "Expert witness testimony available"
```

---

## Geographic Presence

List your operational locations and support capabilities:

```yaml
geographic_presence:
  - region: "Europe"
    locations: ["Brussels, Belgium", "Stuttgart, Germany", "Naples, Italy"]
    capabilities: ["24/7 on-site support", "NATO SECRET facilities"]

  - region: "North America"
    locations: ["Washington DC, USA", "Ottawa, Canada"]
    capabilities: ["SOC operations", "Threat intelligence center"]

  - region: "Asia-Pacific"
    locations: ["Tokyo, Japan", "Seoul, South Korea"]
    capabilities: ["Regional threat intelligence", "Incident response"]
```

---

## How to Use This Template

1. **Copy to Your RFP Project**:
   ```bash
   cp /path/to/rfp-toolkit/.claude/organization/capabilities.md \
      /path/to/your-rfp-project/.claude/organization/capabilities.md
   ```

2. **Populate with YOUR Data**:
   - Replace all example content with your organization's actual capabilities
   - Be specific with numbers, dates, and achievements
   - Include only verifiable differentiators

3. **Use with Win Theme Generator**:
   ```bash
   python3 tools/win-theme-generator.py \
     --rfp-metadata .claude/extracted/rfp-metadata.yaml \
     --capabilities .claude/organization/capabilities.md \
     --output .claude/organization/win-themes.md
   ```

4. **Update Regularly**:
   - Add new certifications as obtained
   - Update past performance with recent projects
   - Refresh personnel qualifications annually

---

**Note**: This is a TEMPLATE. The example content is fictional and should NOT be used in actual proposals. Always use your organization's factual capabilities.
