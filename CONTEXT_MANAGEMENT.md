# 🎯 Context Management Guide

## 📋 Best Approach: File-Based Context

**TL;DR:** Keep your resume and job description in **text files** for easy editing and version control!

---

## 🚀 Quick Start (Recommended)

### **Step 1: Create Your Files**
```bash
cd /home/hduser/projects/silent_screenshot
./setup_context.sh
```

This creates two template files:
- `my_resume.txt` - Your resume/profile
- `job_description.txt` - The job you're applying for

### **Step 2: Edit the Files**
```bash
# Edit with your favorite editor
nano my_resume.txt
nano job_description.txt

# Or use a GUI editor
gedit my_resume.txt
gedit job_description.txt
```

### **Step 3: Load Context**
```bash
./setup_context.sh
```

Done! Context is loaded and ready to use.

---

## 📂 File Structure

### **Recommended Setup:**
```
silent_screenshot/
├── my_resume.txt                    # Your main resume
├── job_description.txt              # Current job applying for
├── interview_context.json           # Auto-generated (don't edit)
├── profiles/                        # Optional: multiple profiles
│   ├── resume_senior.txt
│   ├── resume_mid_level.txt
│   ├── jd_company_a.txt
│   ├── jd_company_b.txt
└── setup_context.sh                 # Setup script
```

---

## ✅ Best Practices

### **1. Keep It Concise**
Your resume file doesn't need to be your full resume! Focus on:
```
✅ Key skills relevant to the role
✅ Major achievements (2-3 sentences each)
✅ Technologies/tools you're expert in
✅ Years of experience
✅ Education/certifications

❌ Full detailed work history
❌ Every single project
❌ Irrelevant jobs
❌ Contact information (not needed by AI)
```

### **Example Good Resume File:**
```text
# Senior Full-Stack Developer

## Summary
5+ years building scalable web applications. Expert in Python, Django, React, 
and AWS. Led teams of 4-6 developers. Specialized in microservices architecture 
and high-traffic systems.

## Key Skills
- Languages: Python, JavaScript, TypeScript, SQL
- Backend: Django, FastAPI, Node.js, PostgreSQL, Redis
- Frontend: React, Vue.js, HTML/CSS
- DevOps: Docker, Kubernetes, AWS (EC2, S3, Lambda), CI/CD
- Other: REST APIs, GraphQL, Microservices, Agile/Scrum

## Notable Achievements
- Built e-commerce platform handling 1M+ daily users
- Reduced API response time by 60% through caching strategy
- Led migration from monolith to microservices (12 services)
- Mentored 3 junior developers

## Experience
Senior Developer at TechCorp (2020-2025)
- Architected microservices for payment system
- Implemented real-time features using WebSockets
- Reduced infrastructure costs by 40%

Mid-Level Developer at StartupXYZ (2018-2020)
- Built REST APIs serving 10K+ requests/minute
- Implemented automated testing (90% coverage)

## Education
BS Computer Science, State University, 2018
AWS Certified Solutions Architect
```

### **Example Good Job Description File:**
```text
# Backend Engineer at InnovateAI

## Company
InnovateAI - Series B startup, 50 employees, AI/ML focus

## Role
Senior Backend Engineer on Platform Team

## Required Skills
- 5+ years Python experience (Django or FastAPI)
- Strong PostgreSQL/database design skills
- Experience with AWS/cloud infrastructure
- RESTful API design
- Microservices architecture
- Docker/Kubernetes
- CI/CD pipelines

## Responsibilities
- Design and build scalable backend services
- Own API layer serving mobile and web clients
- Mentor junior engineers
- Collaborate with ML team on model deployment
- System design and architecture decisions

## Nice to Have
- ML/AI experience
- GraphQL
- Experience with high-traffic systems (100K+ users)
- Open source contributions
- Previous startup experience

## Team & Culture
- Agile team of 6 engineers
- Remote-friendly
- Focus on code quality and testing
- Collaborative environment
- Learning culture

## Technical Stack
Python, FastAPI, PostgreSQL, Redis, Docker, Kubernetes, AWS, 
GitHub Actions, Datadog monitoring
```

---

## 🔄 Managing Multiple Profiles

### **For Different Job Types:**
```bash
# Create profiles directory
mkdir -p profiles

# Create specialized resumes
cp my_resume.txt profiles/resume_backend.txt
cp my_resume.txt profiles/resume_fullstack.txt
cp my_resume.txt profiles/resume_devops.txt

# Edit each to emphasize different skills
nano profiles/resume_backend.txt

# Use specific profile
./setup_context.sh profiles/resume_backend.txt job_description.txt
```

### **For Different Companies:**
```bash
# Save different job descriptions
cp job_description.txt profiles/jd_company_a.txt
cp job_description.txt profiles/jd_company_b.txt

# Edit each with specific JD
nano profiles/jd_company_a.txt

# Load for specific interview
./setup_context.sh my_resume.txt profiles/jd_company_a.txt
```

### **Quick Switch Script:**
Create `switch_profile.sh`:
```bash
#!/bin/bash
# Quick profile switcher

case "$1" in
    "company-a")
        ./setup_context.sh profiles/resume_backend.txt profiles/jd_company_a.txt
        ;;
    "company-b")
        ./setup_context.sh profiles/resume_fullstack.txt profiles/jd_company_b.txt
        ;;
    *)
        echo "Usage: ./switch_profile.sh [company-a|company-b]"
        ;;
esac
```

---

## 🎯 Three Ways to Manage Context

### **Method 1: File-Based (RECOMMENDED)** ⭐
```bash
# Edit files
nano my_resume.txt
nano job_description.txt

# Load
./setup_context.sh

# Pros: Version control, easy editing, reusable
# Cons: Extra step to load
```

### **Method 2: UI-Based**
```
1. Click 🎯 button
2. Paste resume
3. Paste job description
4. Click Save

# Pros: Quick, visual, no command line
# Cons: Typing/pasting, no version control
```

### **Method 3: Hybrid (BEST)** 🏆
```bash
# Keep files for version control
nano my_resume.txt

# Load into system
./setup_context.sh

# Fine-tune in UI if needed
# Click 🎯 to make small edits

# Pros: Best of both worlds
# Cons: None!
```

---

## 📝 Tips for Writing Context Files

### **Resume Tips:**

**DO:**
- ✅ Use bullet points for readability
- ✅ Quantify achievements (1M users, 60% faster, etc.)
- ✅ List specific technologies
- ✅ Mention team leadership/mentoring
- ✅ Keep it 200-400 words

**DON'T:**
- ❌ Write full paragraphs (harder for AI to parse)
- ❌ Include personal info (phone, address)
- ❌ List every single skill
- ❌ Go over 1 page worth of text

### **Job Description Tips:**

**DO:**
- ✅ Include exact technologies mentioned
- ✅ Note years of experience required
- ✅ Mention team size/structure
- ✅ Include company culture/values
- ✅ List both "required" and "nice-to-have"

**DON'T:**
- ❌ Copy entire long job posting
- ❌ Include recruiter contact info
- ❌ Add salary info (irrelevant for AI)
- ❌ Include legal boilerplate

---

## 🔄 Update Workflow

### **Before Each Interview:**
```bash
# 1. Update resume if needed
nano my_resume.txt

# 2. Add/update job description
nano job_description.txt

# 3. Reload context
./setup_context.sh

# 4. Verify in UI
# Open browser, click 🎯, check content

# 5. Start interview!
```

### **For Multiple Interviews Same Day:**
```bash
# Interview 1 at 10am
./setup_context.sh my_resume.txt profiles/jd_company_a.txt
# Do interview

# Interview 2 at 2pm
./setup_context.sh my_resume.txt profiles/jd_company_b.txt
# Do interview
```

---

## 🔍 Checking Current Context

### **Command Line:**
```bash
# View current context
cat interview_context.json | python3 -m json.tool

# Check just resume
jq -r '.resume' interview_context.json

# Check just job description
jq -r '.job_description' interview_context.json
```

### **In UI:**
1. Open browser to `http://localhost:8080`
2. Click 🎯 button
3. See current resume and JD
4. Edit if needed
5. Save changes

---

## 🎓 Advanced: Version Control

### **Using Git:**
```bash
# Initialize git in your project
cd /home/hduser/projects/silent_screenshot
git init

# Add your context files
git add my_resume.txt job_description.txt profiles/

# Commit
git commit -m "Update resume for Backend Engineer role"

# See history
git log --oneline

# Revert to previous version
git checkout HEAD~1 my_resume.txt
```

### **Using Backup:**
```bash
# Create backup before changes
cp my_resume.txt my_resume_backup_$(date +%Y%m%d).txt

# Keep dated versions
cp job_description.txt profiles/jd_companyA_$(date +%Y%m%d).txt
```

---

## 📊 Comparison

| Method | Ease | Version Control | Reusable | Speed |
|--------|------|----------------|----------|-------|
| Files + Script | ⭐⭐⭐⭐⭐ | ✅ | ✅ | Fast |
| UI Only | ⭐⭐⭐⭐ | ❌ | ❌ | Medium |
| Hybrid | ⭐⭐⭐⭐⭐ | ✅ | ✅ | Fast |

---

## 🎯 Recommended Setup

```bash
# 1. Create files (once)
./setup_context.sh

# 2. Edit your resume
nano my_resume.txt
# Add your actual experience, skills, achievements

# 3. Add job description
nano job_description.txt  
# Paste from job posting, edit to key points

# 4. Load it
./setup_context.sh

# 5. Verify
# Open browser, click 🎯, check it looks good

# 6. For future interviews
# Edit files as needed, rerun ./setup_context.sh
```

---

## 🆘 Troubleshooting

### **Script Doesn't Work**
```bash
# Make sure it's executable
chmod +x setup_context.sh

# Run with bash explicitly
bash setup_context.sh
```

### **Context Not Loading in UI**
```bash
# Check file exists
ls -lh interview_context.json

# Validate JSON
python3 -m json.tool interview_context.json

# Restart server
# Press Ctrl+C to stop
# Run ./mobile_setup.sh again
```

### **Files Not Found**
```bash
# Check current directory
pwd
# Should be: /home/hduser/projects/silent_screenshot

# List files
ls -lh *.txt

# Create if missing
./setup_context.sh
```

---

## ✅ Quick Reference

### **Commands:**
```bash
# Create templates
./setup_context.sh

# Load from default files
./setup_context.sh

# Load from custom files
./setup_context.sh path/to/resume.txt path/to/jd.txt

# Edit files
nano my_resume.txt
nano job_description.txt

# Check current context
cat interview_context.json
```

### **Files:**
- `my_resume.txt` - Your resume (edit this!)
- `job_description.txt` - Job description (edit this!)
- `interview_context.json` - Auto-generated (don't edit directly)
- `setup_context.sh` - Setup script

---

## 🎊 Summary

**Best Approach:**
1. ✅ Keep resume and JD in text files
2. ✅ Use `setup_context.sh` to load them
3. ✅ Edit files anytime, reload easily
4. ✅ Use UI for quick tweaks
5. ✅ Version control with git (optional)
6. ✅ Create multiple profiles for different roles

**This gives you:**
- Easy editing (text editor)
- Version control (git)
- Reusability (multiple interviews)
- Quick updates (one command)
- Flexibility (can still use UI)

---

**Now you have a professional, maintainable way to manage your interview context!** 🚀

