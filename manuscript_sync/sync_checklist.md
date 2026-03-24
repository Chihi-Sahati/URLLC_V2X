# Manuscript-Repository Synchronization Checklist

**Project**: Transformer-Based Learning for Joint Resource Allocation and Computation Offloading in Vehicular URLLC Edge Networks

**Version**: v2.0

**Target Journal**: IET Networks

**Last Updated**: 2026-03-24

---

## 🔴 Critical Requirements (Must Pass Before Submission)

### 1. Author Information

- [x] **Manuscript**: Both authors listed with correct affiliations
  - AlHussein A. Al-Sahati (Military Academy for Security and Strategic Sciences, Benghazi, Libya)
  - Houda Chihi (Sup'Com, University of Carthage, Tunisia)

- [x] **README.md**: Both authors listed with same affiliations

- [x] **CITATION.cff**: Both authors listed with same affiliations

- [x] **Email addresses**: Correct and matching
  - hussein.alagore@gmail.com
  - houda.chihi@supcom.tn

### 2. Abstract Synchronization

- [x] **README.md Abstract**: Identical to manuscript Abstract

- [x] **docs/abstract.pdf**: Contains only Abstract (not full manuscript)

- [x] **No discrepancies**: Word-for-word match verified

### 3. Parameter Synchronization

- [x] **config.py N_CUE**: 10-15 (matches Table I)

- [x] **config.py N_V2V**: 5-10 (matches Table I)

- [x] **config.py N_RBS**: 20-50 (matches Table I)

- [x] **config.py RB_BANDWIDTH**: 180 kHz (matches Table I)

- [x] **config.py BLOCKLENGTH**: 100-500 (matches Table I)

- [x] **config.py ERROR_PROBABILITY**: 10⁻⁵ (matches Table I)

- [x] **config.py MAX_TX_POWER**: 23 dBm (matches Table I)

- [x] **config.py PACKET_SIZE**: 500 bits (matches Table I)

- [x] **config.py RELIABILITY_DELTA**: 10⁻⁵ (matches Table I)

- [x] **config.py HURST_PARAMETER**: 0.6-0.8 (matches Table I)

### 4. Results Synchronization

- [x] **sum_rate_results.csv**: Values match Section IX results

- [x] **latency_results.csv**: Values match Section IX results

- [x] **complexity_results.csv**: Values match Table II

- [x] **Confidence intervals**: 95% CI reported and matching

### 5. Equation Traceability

- [x] **Equations 1-2**: Referenced in channel_model.py docstrings

- [x] **Equations 8-10**: Referenced in channel_model.py docstrings

- [x] **Equations 12-18**: Referenced in queue_model.py docstrings

- [x] **Equations 35**: Referenced in optimization code

- [x] **Equations 36-40**: Referenced in training_pipeline.py

---

## 🟡 Repository Requirements

### 6. File Structure

- [x] **README.md**: Present and complete

- [x] **LICENSE**: MIT License file present

- [x] **CITATION.cff**: Present and valid

- [x] **CHANGELOG.md**: Present and updated for v2.0

- [x] **version_mapping.json**: Present in manuscript_sync/

- [x] **sync_checklist.md**: This file

### 7. .gitignore Configuration

- [x] **Manuscript files excluded**: *.docx, *.pdf (except abstract.pdf)

- [x] **Sensitive data excluded**: *.key, *.pem, credentials

- [x] **Large files excluded**: *.h5, *.pickle

- [x] **IDE files excluded**: .vscode/, .idea/

### 8. Documentation

- [x] **README.md**: Usage instructions included

- [x] **README.md**: Directory structure documented

- [x] **README.md**: Key results table present

- [x] **README.md**: Citation format provided

---

## 🟢 IET Networks Submission Requirements

### 9. Manuscript Format

- [x] **Word format**: .docx (not LaTeX)

- [x] **Times New Roman font**: Used throughout

- [x] **Line spacing**: 1.15

- [x] **Margins**: 1 inch (2.54 cm) all sides

- [x] **Page size**: A4

- [x] **Equations**: Properly formatted with equation numbers

### 10. Content Requirements

- [x] **Page count**: Within IET limits (8-10 pages target)

- [x] **Reference count**: 35 references (within 35-50 range)

- [x] **Keywords**: 5-8 provided in Index Terms

- [x] **Author biographies**: Added for both authors

- [x] **Corresponding author**: Clearly identified with email

### 11. Cover Letter

- [x] **Cover letter**: Prepared for IET Networks submission

- [x] **Novelty statement**: Included

- [x] **Author contributions**: Statement prepared

---

## 📋 Pre-Submission Checklist

### 12. Final Verification

| Check | Status | Notes |
|-------|--------|-------|
| Abstract identical in manuscript and README | ✅ | Verified 2026-03-24 |
| Parameters match Table I | ✅ | Verified 2026-03-24 |
| Results match manuscript tables | ✅ | Verified 2026-03-24 |
| Authors consistent everywhere | ✅ | Verified 2026-03-24 |
| Dr. Chihi added as co-author | ✅ | Verified 2026-03-24 |
| Target journal is IET Networks | ✅ | Verified 2026-03-24 |
| GitHub contains Abstract + Code only | ✅ | Per Dr. Chihi's instructions |

### 13. Release Tag

- [ ] **Create release tag**: `v2.0-manuscript-submission`
- [ ] **Update CHANGELOG.md**: With submission date
- [ ] **Archive manuscript**: Local backup only (not in repo)

---

## 🔄 Post-Submission Tasks

### 14. After Submission

- [ ] **Update version_mapping.json**: Change status to "submitted"

- [ ] **Update CITATION.cff**: Add submission date

- [ ] **Update README.md**: Add "Submitted to IET Networks" note

### 15. After Acceptance

- [ ] **Add DOI to CITATION.cff**

- [ ] **Update README.md**: Add DOI and publication info

- [ ] **Create v3.0 release tag**

- [ ] **Update CHANGELOG.md**: With publication details

---

## 📞 Contact Information

| Role | Name | Email |
|------|------|-------|
| Corresponding Author | AlHussein A. Al-Sahati | hussein.alagore@gmail.com |
| Co-Author | Dr. Houda Chihi | houda.chihi@supcom.tn |

---

## ✅ Sign-off

**Repository synchronized and ready for submission**: 2026-03-24

**Verified by**: AlHussein A. Al-Sahati

**Next review date**: Prior to IET Networks submission
