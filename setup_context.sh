#!/bin/bash

# Setup Interview Context Script
# Loads resume and job description from files

echo "================================================"
echo "🎯 Interview Context Setup"
echo "================================================"
echo ""

# Default file paths
RESUME_FILE="my_resume.txt"
JD_FILE="job_description.txt"
CONTEXT_FILE="interview_context.json"

# Check if custom files provided as arguments
if [ ! -z "$1" ]; then
    RESUME_FILE="$1"
fi

if [ ! -z "$2" ]; then
    JD_FILE="$2"
fi

# Check if resume file exists
if [ ! -f "$RESUME_FILE" ]; then
    echo "⚠️  Resume file not found: $RESUME_FILE"
    echo ""
    echo "Creating template resume file..."
    cat > "$RESUME_FILE" << 'EOF'
# Your Resume/Profile

## Summary
[Your professional summary - 2-3 sentences]

## Key Skills
- Programming Languages: [Python, JavaScript, etc.]
- Frameworks/Tools: [Django, React, Docker, etc.]
- Databases: [PostgreSQL, MongoDB, etc.]
- Cloud/DevOps: [AWS, Kubernetes, etc.]

## Experience
### [Job Title] at [Company] ([Year-Year])
- Key achievement 1
- Key achievement 2
- Technologies used

### [Previous Job Title] at [Company] ([Year-Year])
- Key achievement 1
- Key achievement 2

## Education
- [Degree] in [Field] from [University], [Year]
- Certifications: [List any relevant certifications]

## Projects (if relevant)
- [Project Name]: Brief description, tech stack, impact
EOF
    echo "✅ Created template: $RESUME_FILE"
    echo "📝 Please edit this file with your information, then run this script again."
    echo ""
    exit 0
fi

# Check if job description file exists
if [ ! -f "$JD_FILE" ]; then
    echo "⚠️  Job description file not found: $JD_FILE"
    echo ""
    echo "Creating template job description file..."
    cat > "$JD_FILE" << 'EOF'
# Job Description

## Company
[Company Name]

## Role
[Job Title]

## Required Skills/Experience
- [Required skill 1]
- [Required skill 2]
- [Required skill 3]
- [Years of experience required]

## Responsibilities
- [Main responsibility 1]
- [Main responsibility 2]
- [Main responsibility 3]

## Nice to Have
- [Bonus skill 1]
- [Bonus skill 2]

## Company Culture/Values
[Any information about company culture, values, or team structure]

## Other Important Details
[Anything else relevant from the job posting]
EOF
    echo "✅ Created template: $JD_FILE"
    echo "📝 Please edit this file with the actual job description, then run this script again."
    echo ""
    exit 0
fi

# Read resume content
echo "📄 Reading resume from: $RESUME_FILE"
RESUME_CONTENT=$(cat "$RESUME_FILE")

# Read job description content
echo "💼 Reading job description from: $JD_FILE"
JD_CONTENT=$(cat "$JD_FILE")

# Escape special characters for JSON
escape_json() {
    python3 -c "import json, sys; print(json.dumps(sys.stdin.read()))" <<< "$1"
}

RESUME_JSON=$(escape_json "$RESUME_CONTENT")
JD_JSON=$(escape_json "$JD_CONTENT")

# Create JSON context file
echo "💾 Creating context file: $CONTEXT_FILE"
cat > "$CONTEXT_FILE" << EOF
{
  "resume": $RESUME_JSON,
  "job_description": $JD_JSON
}
EOF

echo ""
echo "================================================"
echo "✅ Context Setup Complete!"
echo "================================================"
echo ""
echo "📊 Summary:"
echo "  Resume: $(wc -l < "$RESUME_FILE") lines"
echo "  Job Desc: $(wc -l < "$JD_FILE") lines"
echo ""
echo "🎯 Next Steps:"
echo "  1. Start server: ./mobile_setup.sh"
echo "  2. Context will load automatically!"
echo "  3. Click 🎯 button to verify/edit in UI"
echo ""
echo "💡 Tips:"
echo "  - Edit $RESUME_FILE anytime"
echo "  - Edit $JD_FILE anytime"
echo "  - Rerun this script to reload"
echo ""
echo "🚀 You're ready for your interview!"
echo ""

