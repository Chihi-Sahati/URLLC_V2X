# GitHub Repository Setup Instructions

This document provides step-by-step instructions for setting up and uploading the URLLC V2X Edge Computing repository to GitHub.

---

## 📋 Prerequisites

Before starting, ensure you have:

1. **GitHub Account**: Create one at https://github.com if you don't have one
2. **Git installed**: Download from https://git-scm.com/downloads
3. **GitHub CLI (optional)**: Download from https://cli.github.com/

---

## 🚀 Step-by-Step Setup

### Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Fill in the repository details:
   - **Repository name**: `urlLC-v2x-edge-computing`
   - **Description**: Transformer-Based Learning for Joint Resource Allocation and Computation Offloading in Vehicular URLLC Edge Networks
   - **Visibility**: Public (recommended for research)
   - **DO NOT initialize with README** (we already have one)
   - **DO NOT add .gitignore** (we already have one)
   - **License**: None (we already have MIT license)

3. Click "Create repository"

### Step 2: Initialize Local Repository

```bash
# Navigate to the repository files directory
cd /path/to/github_repository_files

# Initialize git repository
git init

# Add all files
git add .

# Check what will be committed
git status
```

### Step 3: Verify Files to be Uploaded

**Required files that should be included:**
- ✅ README.md
- ✅ LICENSE
- ✅ CITATION.cff
- ✅ CHANGELOG.md
- ✅ .gitignore
- ✅ code/ directory with Python files
- ✅ simulations/results/ directory with CSV files
- ✅ manuscript_sync/ directory
- ✅ docs/ directory (for abstract.pdf)

**Files that should be EXCLUDED (via .gitignore):**
- ❌ *.docx (manuscript files)
- ❌ *.pdf (except docs/abstract.pdf)
- ❌ Sensitive data files

### Step 4: Commit and Push

```bash
# Create initial commit
git commit -m "Initial commit: v2.0 manuscript submission

- Added TLS implementation for URLLC resource allocation
- Added co-author Dr. Houda Chihi
- Updated for IET Networks submission
- Includes simulation results matching manuscript tables"

# Set main branch
git branch -M main

# Add remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/urlLC-v2x-edge-computing.git

# Push to GitHub
git push -u origin main
```

### Step 5: Create Release Tag

```bash
# Create v2.0 release tag
git tag -a v2.0-manuscript-submission -m "Version 2.0: IET Networks submission

Key updates:
- Added co-author: Dr. Houda Chihi
- Target journal: IET Networks
- 40 mathematical formulations
- Simulation results with 95% CI"

# Push the tag
git push origin v2.0-manuscript-submission
```

---

## 📝 Post-Upload Tasks

### Step 6: Add Repository Topics

Go to your repository on GitHub and add the following topics:

```
urlLC
vehicular-networks
edge-computing
transformer
resource-allocation
machine-learning
wireless-communications
5g
6g
v2x
```

### Step 7: Create GitHub Release

1. Go to your repository → Releases → Draft a new release
2. Choose tag: `v2.0-manuscript-submission`
3. Release title: `v2.0 - IET Networks Submission`
4. Description:
```markdown
## Transformer-Based Learning for Joint Resource Allocation and Computation Offloading in Vehicular URLLC Edge Networks

### What's New
- Added co-author: Dr. Houda Chihi (Sup'Com, University of Carthage)
- Target journal: IET Networks
- 40 mathematical formulations for URLLC resource allocation
- Comprehensive Monte Carlo simulation results

### Key Results
- TLS achieves 94.7% of optimal solution quality
- Computation time reduced by 3 orders of magnitude
- Sub-millisecond inference time for URLLC requirements

### Authors
- AlHussein A. Al-Sahati (Corresponding Author)
- Houda Chihi (Co-Author)

### Citation
See CITATION.cff for citation information.
```

### Step 8: Enable GitHub Pages (Optional)

If you want to create a project website:

1. Go to Settings → Pages
2. Source: Deploy from a branch
3. Branch: main / (root)
4. Save

---

## ⚠️ Important Reminders

### Per Dr. Chihi's Instructions:

1. **DO NOT upload the full manuscript** to GitHub
2. **Only Abstract + Code** should be in the repository
3. The full manuscript is submitted to IET Networks only
4. `docs/abstract.pdf` contains ONLY the abstract

### Security Checklist:

- [ ] No manuscript files (*.docx) uploaded
- [ ] No sensitive credentials in code
- [ ] .gitignore properly configured
- [ ] API keys and secrets excluded

---

## 📊 Verify Repository Contents

After upload, verify your repository contains:

```
urlLC-v2x-edge-computing/
├── README.md              ✅
├── LICENSE                ✅
├── CITATION.cff           ✅
├── CHANGELOG.md           ✅
├── .gitignore             ✅
├── code/
│   ├── tls_model/         ✅
│   ├── optimization/      ✅
│   ├── simulation/        ✅
│   └── utils/
│       └── config.py      ✅
├── simulations/
│   └── results/
│       ├── complexity_results.csv  ✅
│       ├── latency_results.csv     ✅
│       └── sum_rate_results.csv    ✅
├── docs/
│   └── abstract.pdf       ✅ (Abstract only!)
└── manuscript_sync/
    ├── version_mapping.json  ✅
    └── sync_checklist.md     ✅
```

---

## 🔄 Sync Workflow for Future Updates

When making changes:

```bash
# 1. Update the code
# 2. Verify config.py matches Table I
# 3. Update CHANGELOG.md
# 4. Update version_mapping.json sync_date

git add .
git commit -m "Description of changes"
git push origin main
```

---

## 📧 Contact

For questions about the repository:

- **AlHussein A. Al-Sahati**: hussein.alagore@gmail.com
- **Dr. Houda Chihi**: houda.chihi@supcom.tn

---

*Last updated: 2026-03-24*
