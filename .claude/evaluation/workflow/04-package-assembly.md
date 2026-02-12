# Package Assembly Workflow

> Purpose: Create professional DOCX deliverable package.

## Workflow
1.  **Configure**: Ensure `rfp_config.json` has the correct `packaging` settings.
2.  **Run Tool**: Execute the package generator script.
    ```bash
    ./tools/generate_proposal_package.py
    ```
3.  **Verify**: Check the output directory (default: `Proposal_Package/`) for all expected files.

## Package Structure
The script will generate:
-   **Methodology**: `02-CYBERSECURITY-METHODOLOGY.docx`
-   **Team Credentials**: `03-TEAM-CREDENTIALS.docx`
-   **Pricing**: `04-PRICING-BREAKDOWN.docx`
-   **Integration Guide**: `01-INTEGRATION-GUIDE.docx` (if configured)
-   **QA Report**: `06-QUALITY-ASSURANCE.docx` (Self-assessment)

## Customization
To add specific files to the package, edit `rfp_config.json` under `packaging.documents`.
