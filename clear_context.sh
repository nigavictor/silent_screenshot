#!/bin/bash

# Clear Interview Context
# Removes resume and job description from the system

cd /home/hduser/projects/silent_screenshot

echo "=========================================="
echo "🧹 Clearing Interview Context"
echo "=========================================="
echo ""

if [ -f "interview_context.json" ]; then
    echo "📄 Current context file found"
    echo ""
    
    # Show current content (first few lines)
    if command -v jq &> /dev/null; then
        echo "Current context:"
        jq -r '.resume | length' interview_context.json 2>/dev/null | xargs -I {} echo "  Resume: {} characters"
        jq -r '.job_description | length' interview_context.json 2>/dev/null | xargs -I {} echo "  Job Description: {} characters"
        echo ""
    fi
    
    read -p "Are you sure you want to clear the context? (y/N): " confirm
    
    if [[ "$confirm" =~ ^[Yy]$ ]]; then
        # Create empty context
        echo '{"resume": "", "job_description": ""}' > interview_context.json
        echo "✅ Context cleared successfully!"
        echo ""
        echo "The interview assistant will now operate without resume/JD context."
    else
        echo "❌ Context clearing cancelled"
    fi
else
    echo "ℹ️  No context file found. Creating empty context..."
    echo '{"resume": "", "job_description": ""}' > interview_context.json
    echo "✅ Empty context file created"
fi

echo ""
echo "=========================================="
echo "To add new context:"
echo "  1. Open the app in browser"
echo "  2. Click 🎯 button (top right)"
echo "  3. Paste resume and job description"
echo "  4. Click 'Save Context'"
echo ""
echo "Or edit: ./interview_context.json"
echo "=========================================="
echo ""

