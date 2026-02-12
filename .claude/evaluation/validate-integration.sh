#!/bin/bash
# Validation Script: Evaluation Framework Integration
# Verifies that evaluation directories and baseline checkpoint were created correctly

set -e

echo "=================================================="
echo "  Evaluation Framework Integration Validation"
echo "=================================================="
echo ""

ERRORS=0
WARNINGS=0

# Function to check directory
check_directory() {
    local dir=$1
    local desc=$2

    if [ -d "$dir" ]; then
        echo "✅ $desc: $dir"
    else
        echo "❌ $desc missing: $dir"
        ((ERRORS++))
    fi
}

# Function to check file
check_file() {
    local file=$1
    local desc=$2

    if [ -f "$file" ]; then
        echo "✅ $desc: $file"
    else
        echo "❌ $desc missing: $file"
        ((ERRORS++))
    fi
}

# 1. Check directory structure
echo "Checking directory structure..."
check_directory ".claude/evaluation" "Evaluation root"
check_directory ".claude/evaluation/outputs" "Outputs directory"
check_directory ".claude/evaluation/outputs/requirements" "Requirements directory"
check_directory ".claude/evaluation/outputs/assessments" "Assessments directory"
check_directory ".claude/evaluation/outputs/analysis" "Analysis directory"
check_directory ".claude/evaluation/outputs/checkpoints" "Checkpoints directory"

echo ""

# 2. Check baseline checkpoint
echo "Checking baseline checkpoint..."
check_file ".claude/evaluation/outputs/checkpoints/baseline-checkpoint.yaml" "Baseline checkpoint"

if [ -f ".claude/evaluation/outputs/checkpoints/baseline-checkpoint.yaml" ]; then
    # Validate YAML syntax
    if command -v python3 &> /dev/null; then
        python3 -c "
import yaml
import sys
try:
    with open('.claude/evaluation/outputs/checkpoints/baseline-checkpoint.yaml') as f:
        data = yaml.safe_load(f)
        if not data:
            print('❌ Checkpoint file is empty')
            sys.exit(1)
        if 'checkpoint' not in data:
            print('❌ Missing checkpoint key in YAML')
            sys.exit(1)
        if 'quality_gates' not in data['checkpoint']:
            print('❌ Missing quality_gates in checkpoint')
            sys.exit(1)

        gates = data['checkpoint']['quality_gates']
        required_gates = ['phase_1_gate', 'phase_2_gate', 'phase_3_gate']
        for gate in required_gates:
            if gate not in gates:
                print(f'❌ Missing quality gate: {gate}')
                sys.exit(1)

        print('✅ Valid YAML with all 3 quality gates')
except yaml.YAMLError as e:
    print(f'❌ Invalid YAML syntax: {e}')
    sys.exit(1)
except Exception as e:
    print(f'❌ Validation error: {e}')
    sys.exit(1)
"
        if [ $? -ne 0 ]; then
            ((ERRORS++))
        fi
    else
        echo "⚠️  Python not available - skipping YAML validation"
        ((WARNINGS++))
    fi
fi

echo ""

# 3. Check evaluation README
echo "Checking evaluation documentation..."
check_file ".claude/evaluation/README.md" "Evaluation README"

echo ""

# 4. Check roadmap quality gates (if roadmap exists)
if [ -f ".claude/organization/roadmap.md" ]; then
    echo "Checking roadmap quality gates..."

    GATE_COUNT=$(grep -c "Quality Gate" .claude/organization/roadmap.md || true)

    if [ "$GATE_COUNT" -ge 3 ]; then
        echo "✅ Quality gates present in roadmap ($GATE_COUNT found, expected ≥3)"
    elif [ "$GATE_COUNT" -gt 0 ]; then
        echo "⚠️  Partial quality gates in roadmap (found $GATE_COUNT, expected 3)"
        ((WARNINGS++))
    else
        echo "❌ No quality gates in roadmap (found 0, expected 3)"
        ((ERRORS++))
    fi
else
    echo "⚠️  Roadmap not found - skipping quality gate check"
    echo "   (Roadmap created in Step 5, may not exist yet)"
    ((WARNINGS++))
fi

echo ""

# 5. Check if RFP metadata exists (optional integration)
if [ -f ".claude/extracted/rfp-metadata.yaml" ]; then
    echo "Checking RFP metadata integration..."

    # Check if metadata is referenced in checkpoint
    if grep -q "rfp_id" .claude/evaluation/outputs/checkpoints/baseline-checkpoint.yaml 2>/dev/null; then
        echo "✅ RFP metadata integrated into checkpoint"
    else
        echo "⚠️  RFP metadata exists but not referenced in checkpoint"
        echo "   (This is OK - integration is optional)"
        ((WARNINGS++))
    fi
else
    echo "ℹ️  No RFP metadata file found (Step 1 auto-extraction not used)"
    echo "   (This is OK - auto-extraction is optional)"
fi

echo ""

# Summary
echo "=================================================="
echo "  Validation Summary"
echo "=================================================="
echo ""

if [ $ERRORS -eq 0 ] && [ $WARNINGS -eq 0 ]; then
    echo "✅ ALL CHECKS PASSED"
    echo ""
    echo "Evaluation framework successfully initialized!"
    echo ""
    exit 0
elif [ $ERRORS -eq 0 ]; then
    echo "✅ PASSED WITH WARNINGS"
    echo ""
    echo "Errors: $ERRORS"
    echo "Warnings: $WARNINGS"
    echo ""
    echo "Evaluation framework initialized but has minor issues."
    echo "Review warnings above and address if needed."
    echo ""
    exit 0
else
    echo "❌ VALIDATION FAILED"
    echo ""
    echo "Errors: $ERRORS"
    echo "Warnings: $WARNINGS"
    echo ""
    echo "Evaluation framework initialization incomplete."
    echo "Review errors above and re-run Step 8."
    echo ""
    exit 1
fi
