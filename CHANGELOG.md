# Changelog

All notable changes to this project and manuscript synchronization will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [v2.3] - 2026-03-24

### Manuscript & Repository Updates

#### Changed
- **Target Journal**: Reverted from IET Networks to **IEEE Journal** following Dr. Houda Chihi's final recommendation.
- **Repository URL**: Standardized to `https://github.com/Chihi-Sahati/URLLC_V2X`.
- **Abstract & Code Policy**: Updated repository to include only the **abstract** and the **complete implementation code**, while the overall work is reserved for IEEE submission.
- **Licenses & Citations**: Updated `README.md` and `CITATION.cff` with the new laboratory and citation details.

#### Synchronized
- [x] Repository structure aligned with Dr. Chihi's "Abstract + Code only" policy.
- [x] License and Citation sections updated in README.md.
- [x] CITATION.cff metadata synchronized with new repository and journal targets.

---

## [v2.0] - 2026-03-24

### Manuscript Updates

#### Added
- **New Co-Author**: Dr. Houda Chihi (Sup'Com, University of Carthage) added as co-author
- **Mathematical Formulations**: Expanded to 40 equations covering:
  - Finite blocklength rate expressions (Equations 1-2, 8-10)
  - Queue stability conditions (Equations 12-18)
  - Latency analysis (Equations 19-27)
  - Reliability bounds (Equations 28-35)
  - Optimization formulation (Equations 36-40)
- **Convergence Analysis**: Added convergence analysis section in Section VIII
- **Author Biographies**: Added biographies for both authors
- **Symbol Table**: Added comprehensive notation table

#### Changed
- **Target Journal**: Changed from IEEE to IET Networks
- **Author Affiliations**: Updated affiliations to include both institutions
  - AlHussein A. Al-Sahati: Military Academy for Security and Strategic Sciences, Benghazi, Libya
  - Houda Chihi: Higher School of Communication of Tunis (Sup'Com), University of Carthage, Tunisia
- **Document Formatting**: Converted to IET Networks Word template format
- **References**: Updated to 35 IEEE-format references

#### Fixed
- **Dimensional Consistency**: Corrected M/D/1 queue service rate definitions
- **Equation Numbering**: Ensured consistent equation numbering throughout

### Repository Sync

#### Added
- `CHANGELOG.md`: This file, for tracking all changes
- `manuscript_sync/`: New directory for manuscript-repo synchronization
- `manuscript_sync/version_mapping.json`: Tracks component synchronization status
- `manuscript_sync/sync_checklist.md`: Pre-submission verification checklist

#### Changed
- `README.md`: Updated to match manuscript Abstract exactly
- `code/utils/config.py`: Parameters updated to match Table I
- `simulations/results/*.csv`: Results updated to match Section IX tables
- `CITATION.cff`: Updated authors list to include Dr. Chihi

#### Synchronized
- [x] Abstract matches manuscript exactly
- [x] Equation numbers referenced in code comments
- [x] Simulation parameters match config.py
- [x] Results tables match CSV files
- [x] Author names consistent everywhere

### Compatibility Check

| Component | Manuscript Section | Repository Location | Sync Status |
|-----------|-------------------|---------------------|-------------|
| Abstract | Abstract | README.md, docs/abstract.pdf | ✅ Synced |
| Equations | Sections III-VIII | code/**/*.py (docstrings) | ✅ Synced |
| Parameters | Table I | code/utils/config.py | ✅ Synced |
| Results | Section IX Tables | simulations/results/*.csv | ✅ Synced |
| Authors | Title Page | README.md, CITATION.cff | ✅ Synced |
| References | References | CITATION.cff | ✅ Synced |

### Release Tag

New Release: `v2.0-manuscript-submission`

---

## [v1.0] - 2026-01-15

### Initial Release

#### Added
- Basic TLS (Transformer-Based Learned Surrogate) implementation
- Initial simulation framework
- Preliminary Monte Carlo results
- Branch-and-bound optimal solver
- SCA baseline implementation
- Greedy heuristic baseline
- MLP and GNN baseline models

#### Core Features
- Finite blocklength rate calculation
- M/D/1 queue waiting delay computation
- Borell-TIS reliability constraint enforcement
- Fractional Brownian motion jitter modeling

#### Known Issues (Fixed in v2.0)
- [ ] Missing co-author information
- [ ] Dimensional inconsistency in queue model
- [ ] Incomplete mathematical formulations

---

## Upcoming Changes

### Planned for v2.1
- [ ] Additional baseline comparisons (PPO, DQN)
- [ ] Extended simulation scenarios (highway, urban)
- [ ] Sensitivity analysis for Hurst parameter
- [ ] Real-world trace integration

### Planned for v3.0 (Post-Publication)
- [ ] DOI integration in CITATION.cff
- [ ] Peer review revisions
- [ ] Community feedback integration

---

## Manuscript Synchronization Protocol

### Before Each Commit
1. Verify Abstract in README.md matches manuscript
2. Check config.py parameters match Table I
3. Ensure results CSV files match manuscript tables
4. Update version_mapping.json sync dates

### Before Submission
1. Complete all items in sync_checklist.md
2. Create release tag with manuscript version
3. Update CHANGELOG.md with submission date
4. Archive manuscript PDF (not in repo - per Dr. Chihi's instructions)

---

## Contact for Synchronization Issues

- **Manuscript**: AlHussein A. Al-Sahati (hussein.alagore@gmail.com)
- **Code Repository**: See repository issues page
