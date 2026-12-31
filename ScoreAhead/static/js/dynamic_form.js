/**
 * static/js/dynamic_form.js
 * 
 * ScoreAhead — Multi-University Adaptive Academic Form Controller
 * Supports:
 * - Gujarat Technological University (GTU): 10-point scale (AA, AB, BB, BC, CC, CD, DD, FF) & SPI/CPI
 * - Gujarat University (GU): 10-point UGC CBCS scale (O, A+, A, B+, B, C, P, F) & SGPA/CGPA
 * - Other University / Autonomous: Universal 10-point scale / percentage & GPA/Marks
 * - Real-time Course filtering by University and Education Tier
 * - Official University curriculum subject populations
 */

window.ScoreAheadData = window.EduPredictData = window.ScoreAheadData || window.EduPredictData || {};

document.addEventListener("DOMContentLoaded", function () {
  const univSelect = document.getElementById("university_id");
  const levelSelect = document.getElementById("education_level");
  const courseSelect = document.getElementById("course_id");
  const streamSelect = document.getElementById("stream_name");
  const mediumSelect = document.getElementById("medium_of_study");

  const term1Container = document.getElementById("term1_subjects_list");
  const term2Container = document.getElementById("term2_subjects_list");

  const addTerm1Btn = document.getElementById("add_term1_subject_btn");
  const addTerm2Btn = document.getElementById("add_term2_subject_btn");

  if (!levelSelect || !courseSelect) return;

  const appData = window.ScoreAheadData || window.EduPredictData || {};
  const catalog = appData.levels || [];
  const universities = appData.universities || [];
  const gtuGrades = appData.gtu_grades || [];
  const guGrades = appData.gu_grades || [];
  const currentRecord = appData.currentRecord || {};

  function getLevelConfig(levelId) {
    return catalog.find(l => l.id === levelId) || catalog[0];
  }

  function getCourseConfig(levelConfig, courseId) {
    return (levelConfig.courses || []).find(c => c.id === courseId);
  }

  function getUniversityConfig(univId) {
    return universities.find(u => u.id === univId) || universities[0];
  }

  function getGradeOptionsForUniversity(univId) {
    if (univId === "gu") {
      return guGrades.length > 0 ? guGrades : [
        { code: "O+", label: "Grade O+ (10.0 — Distinction)" },
        { code: "O", label: "Grade O (10.0 — Outstanding)" },
        { code: "A+", label: "Grade A+ (9.0 — Excellent)" },
        { code: "A", label: "Grade A (8.0 — Very Good)" },
        { code: "B+", label: "Grade B+ (7.0 — Good)" },
        { code: "B", label: "Grade B (6.0 — Above Avg)" },
        { code: "C", label: "Grade C (5.0 — Average)" },
        { code: "P", label: "Grade P (4.0 — Pass)" },
        { code: "F", label: "Grade F (0.0 — Fail / Backlog)" }
      ];
    } else {
      // GTU or default
      return gtuGrades.length > 0 ? gtuGrades : [
        { code: "AA", label: "Grade AA (10.0 — Outstanding)" },
        { code: "AB", label: "Grade AB (9.0 — Excellent)" },
        { code: "BB", label: "Grade BB (8.0 — Very Good)" },
        { code: "BC", label: "Grade BC (7.0 — Good)" },
        { code: "CC", label: "Grade CC (6.0 — Fair)" },
        { code: "CD", label: "Grade CD (5.0 — Average)" },
        { code: "DD", label: "Grade DD (4.0 — Pass)" },
        { code: "FF", label: "Grade FF (0.0 — Fail / Backlog)" }
      ];
    }
  }

  function updateUniversityBadge() {
    const univId = univSelect ? univSelect.value : "gtu";
    const levelId = levelSelect.value;
    const badgeContainer = document.getElementById("univ_grading_badge_pill");
    if (!badgeContainer) return;

    if (levelId === "school") {
      badgeContainer.innerHTML = `
        <span class="badge bg-info-subtle text-info-emphasis border border-info-subtle px-3 py-2 small fw-semibold">
          <i class="bi bi-award-fill me-1 text-info"></i> Secondary & Higher Secondary Board Scale (0 - 100%)
        </span>
      `;
    } else if (univId === "gu") {
      badgeContainer.innerHTML = `
        <span class="badge bg-success-subtle text-success-emphasis border border-success-subtle px-3 py-2 small fw-semibold">
          <i class="bi bi-award-fill me-1 text-success"></i> Gujarat University (GU) CBCS Scale: O+ (10), O (10), A+ (9), A (8), B+ (7), B (6), C (5), P (4), F (0) • SGPA
        </span>
      `;
    } else if (univId === "gtu") {
      badgeContainer.innerHTML = `
        <span class="badge bg-primary-subtle text-primary border border-primary-subtle px-3 py-2 small fw-semibold">
          <i class="bi bi-award-fill me-1 text-primary"></i> Gujarat Technological University (GTU) Scale: AA (10), AB (9), BB (8), BC (7), CC (6), CD (5), DD (4), FF (0) • SPI
        </span>
      `;
    } else {
      badgeContainer.innerHTML = `
        <span class="badge bg-secondary-subtle text-secondary-emphasis border border-secondary-subtle px-3 py-2 small fw-semibold">
          <i class="bi bi-award-fill me-1 text-secondary"></i> Autonomous / Other University Scale: Standard 10-Point & Percentage
        </span>
      `;
    }
  }

  const UNIV_LEVEL_MAP = {
    "gtu": [
      { id: "college_pg", name: "Postgraduate (PG) — MCA, MBA, M.Tech, M.Pharm" },
      { id: "college_ug", name: "Undergraduate (UG) — B.Tech (13 Branches), B.Pharm" },
      { id: "diploma", name: "Polytechnic & Diploma Education (GTU)" }
    ],
    "gu": [
      { id: "college_ug", name: "Undergraduate (UG) — BCA, BBA, B.Com, B.Sc, B.A., B.Ed, Law" },
      { id: "college_pg", name: "Postgraduate (PG) — M.A., MCA, M.Com, MBA, M.Sc, MSW, LLM" }
    ],
    "other": [
      { id: "school", name: "School Education (10th SSC, 11th & 12th Board / CBSE)" },
      { id: "college_ug", name: "College / University Undergraduate (UG)" },
      { id: "college_pg", name: "College / University Postgraduate (PG)" },
      { id: "diploma", name: "Polytechnic & Diploma Education" }
    ]
  };

  function updateEducationLevels(univId, preserveCurrent = true) {
    if (!levelSelect) return;
    const allowed = UNIV_LEVEL_MAP[univId] || UNIV_LEVEL_MAP["other"];
    const currentVal = levelSelect.value;
    
    levelSelect.innerHTML = "";
    let matched = false;
    allowed.forEach(lvl => {
      const opt = document.createElement("option");
      opt.value = lvl.id;
      opt.textContent = lvl.name;
      if (preserveCurrent && currentVal === lvl.id) {
        opt.selected = true;
        matched = true;
      }
      levelSelect.appendChild(opt);
    });

    if (!matched && levelSelect.options.length > 0) {
      levelSelect.selectedIndex = 0;
    }
  }

  function updateCourses(initialLoad = false) {
    const univId = univSelect ? univSelect.value : "gtu";
    const levelId = levelSelect.value;
    const levelCfg = getLevelConfig(levelId);

    // Filter courses strictly by university and tier
    let courses = levelCfg.courses || [];
    if (levelId === "school") {
      if (univId !== "other") {
        courses = [];
      }
    } else {
      courses = courses.filter(c => {
        if (!c.universities || c.universities.length === 0) return true;
        return c.universities.includes(univId);
      });
    }

    courseSelect.innerHTML = "";
    if (courses.length === 0) {
      const opt = document.createElement("option");
      opt.value = "";
      opt.textContent = "No courses available for this selection";
      courseSelect.appendChild(opt);
    } else {
      courses.forEach(c => {
        const opt = document.createElement("option");
        opt.value = c.id;
        opt.textContent = c.name;
        if (initialLoad && currentRecord.course_id === c.id) {
          opt.selected = true;
        }
        courseSelect.appendChild(opt);
      });
    }

    updateUniversityBadge();
    updateTermsAndStreams(initialLoad);
  }

  function updateTermsAndStreams(initialLoad = false) {
    const levelId = levelSelect.value;
    const levelCfg = getLevelConfig(levelId);
    const courseId = courseSelect.value;
    const courseCfg = getCourseConfig(levelCfg, courseId);
    const univId = univSelect ? univSelect.value : "gtu";

    // Update Score Units in form
    const isPercentage = levelCfg.scoring_system === "percentage";
    let scoreUnitText = "SPI (0-10)";
    if (isPercentage) {
      scoreUnitText = "%";
    } else if (univId === "gu") {
      scoreUnitText = "GU SGPA (0-10)";
    } else if (univId === "gtu") {
      scoreUnitText = "GTU SPI (0-10)";
    } else {
      scoreUnitText = "Score / GPA (0-10)";
    }

    const unitBadges = document.querySelectorAll(".score-unit-badge");
    unitBadges.forEach(b => {
      b.textContent = scoreUnitText;
    });

    const scoreInputs = document.querySelectorAll(".score-input-field");
    scoreInputs.forEach(inp => {
      inp.placeholder = isPercentage ? "e.g. 78.5" : (univId === "gu" ? "e.g. 8.4" : "e.g. 8.25");
      inp.max = isPercentage ? "100" : "10";
    });

    // Update Term Labels
    const term1Label = document.getElementById("term1_title_label");
    const term2Label = document.getElementById("term2_title_label");
    const term1SubLabel = document.getElementById("term1_sub_section_label");
    const term2SubLabel = document.getElementById("term2_sub_section_label");
    const targetLabel = document.getElementById("target_term_display");

    const t1Name = (courseCfg && courseCfg.terms && courseCfg.terms[0]) || "Previous Semester / Term 1";
    const t2Name = (courseCfg && courseCfg.terms && courseCfg.terms[1]) || "Current Semester / Term 2";

    if (term1Label) term1Label.textContent = t1Name;
    if (term2Label) term2Label.textContent = t2Name;
    if (term1SubLabel) term1SubLabel.textContent = t1Name + " Subjects";
    if (term2SubLabel) term2SubLabel.textContent = t2Name + " Subjects";
    if (targetLabel) targetLabel.textContent = (courseCfg && courseCfg.target_term) || "Upcoming Semester / Target Exam";

    // Update Streams based on course and selected Medium of Study
    if (streamSelect) {
      streamSelect.innerHTML = "";
      const streams = (courseCfg && courseCfg.streams) || [];
      const mediumVal = mediumSelect ? mediumSelect.value : "english";

      let matchedIndex = -1;
      streams.forEach((s, idx) => {
        const opt = document.createElement("option");
        opt.value = s.id || s.name;
        opt.textContent = s.name;

        const isGuStream = (s.id && s.id.includes("_gu")) || s.name.includes("ગુજરાતી") || s.name.toLowerCase().includes("gujarati");
        const isHiStream = (s.id && s.id.includes("_hi")) || s.name.includes("हिन्दी") || s.name.toLowerCase().includes("hindi");
        const isEnStream = (s.id && s.id.includes("_en")) || s.name.includes("English") || s.name.includes("અંગ્રેજી") || s.id === "general";

        if (initialLoad && currentRecord.stream_name && (currentRecord.stream_name === s.name || currentRecord.stream_name === s.id)) {
          opt.selected = true;
          matchedIndex = idx;
        } else if (!initialLoad && matchedIndex === -1) {
          if (mediumVal === "gujarati" && isGuStream) {
            opt.selected = true;
            matchedIndex = idx;
          } else if (mediumVal === "hindi" && isHiStream) {
            opt.selected = true;
            matchedIndex = idx;
          } else if (mediumVal === "english" && isEnStream) {
            opt.selected = true;
            matchedIndex = idx;
          }
        }
        streamSelect.appendChild(opt);
      });

      if (streams.length === 0) {
        const opt = document.createElement("option");
        opt.value = "General";
        opt.textContent = "General";
        streamSelect.appendChild(opt);
      } else if (matchedIndex === -1 && streamSelect.options.length > 0) {
        streamSelect.selectedIndex = 0;
      }
    }

    // Populate Subjects:
    // If initialLoad and user has saved subjects for this course, restore them.
    // Otherwise populate default curriculum subjects.
    if (initialLoad && Array.isArray(currentRecord.subjects) && currentRecord.subjects.length > 0) {
      restoreSavedSubjects(currentRecord.subjects, levelCfg.scoring_system);
    } else {
      populateDefaultSubjects();
    }
  }

  function restoreSavedSubjects(subjectsList, scoringSystem) {
    if (!term1Container || !term2Container) return;
    term1Container.innerHTML = "";
    term2Container.innerHTML = "";

    subjectsList.forEach(s => {
      const termNum = s.term === 2 ? 2 : 1;
      const targetContainer = termNum === 2 ? term2Container : term1Container;
      addSubjectRow(
        targetContainer, 
        s.name || "", 
        scoringSystem, 
        termNum, 
        s.theory_grade || s.grade || "", 
        s.marks !== null && s.marks !== undefined ? s.marks : "",
        s.credits || 4,
        s.practical_grade || "NA",
        s.status || "regular"
      );
    });

    // If either container ended up empty, ensure at least one empty row
    if (term1Container.children.length === 0) {
      addSubjectRow(term1Container, "", scoringSystem, 1);
    }
    if (term2Container.children.length === 0) {
      addSubjectRow(term2Container, "", scoringSystem, 2);
    }
  }

  function populateDefaultSubjects() {
    if (!term1Container || !term2Container) return;
    const levelId = levelSelect.value;
    const levelCfg = getLevelConfig(levelId);
    const courseId = courseSelect.value;
    const courseCfg = getCourseConfig(levelCfg, courseId);

    term1Container.innerHTML = "";
    term2Container.innerHTML = "";

    let t1Subs = [];
    let t2Subs = [];

    const selectedStreamVal = streamSelect ? streamSelect.value : "";
    let activeStream = null;
    if (courseCfg && courseCfg.streams && courseCfg.streams.length > 0) {
      activeStream = courseCfg.streams.find(s => (s.id === selectedStreamVal || s.name === selectedStreamVal));
      if (!activeStream) {
        activeStream = courseCfg.streams[0];
      }
    }

    if (activeStream) {
      t1Subs = activeStream.term1_subjects || [];
      t2Subs = activeStream.term2_subjects || [];
    }

    // Fallback if not explicitly split
    if (t1Subs.length === 0 && t2Subs.length === 0 && activeStream && activeStream.subjects) {
      const allSubs = activeStream.subjects;
      const mid = Math.ceil(allSubs.length / 2);
      t1Subs = allSubs.slice(0, mid);
      t2Subs = allSubs.slice(mid);
    }

    if (t1Subs.length === 0) {
      addSubjectRow(term1Container, "", levelCfg.scoring_system, 1);
    } else {
      t1Subs.forEach(subName => {
        addSubjectRow(term1Container, subName, levelCfg.scoring_system, 1);
      });
    }

    if (t2Subs.length === 0) {
      addSubjectRow(term2Container, "", levelCfg.scoring_system, 2);
    } else {
      t2Subs.forEach(subName => {
        addSubjectRow(term2Container, subName, levelCfg.scoring_system, 2);
      });
    }
  }

  window.recalcScores = function() {
    if (typeof recalculateTermScores === "function") {
      recalculateTermScores();
    }
  };

  function recalculateTermScores() {
    const levelId = levelSelect.value;
    const levelCfg = getLevelConfig(levelId);
    const scoringSystem = levelCfg.scoring_system;

    function calculateContainer(container) {
      if (!container) return null;
      const rows = container.querySelectorAll(".subject-item-box");
      if (rows.length === 0) return null;

      let termBacklogs = 0;
      let hasRecheck = false;
      let hasRemedialCleared = false;

      if (scoringSystem === "percentage") {
        let totalMarks = 0;
        let count = 0;
        rows.forEach(r => {
          const scoreInput = r.querySelector("input[name='subject_scores[]']");
          const practicalInput = r.querySelector("input[name='subject_practical_scores[]']");
          const statusSelect = r.querySelector("select[name='subject_statuses[]']");
          const status = statusSelect ? statusSelect.value : "regular";

          if (status === "recheck_applied" || status === "reassess_applied") hasRecheck = true;
          if (status === "remedial_cleared") hasRemedialCleared = true;

          if (scoreInput && scoreInput.value !== "") {
            const thVal = parseFloat(scoreInput.value);
            if (!isNaN(thVal)) {
              let finalVal = thVal;
              if (practicalInput && practicalInput.value !== "") {
                const prVal = parseFloat(practicalInput.value);
                if (!isNaN(prVal)) {
                  finalVal = Math.round(((thVal * 0.70) + (prVal * 0.30)) * 10) / 10;
                }
              }
              if (thVal < 35 || status === "remedial_pending") {
                termBacklogs++;
                r.classList.add("border-danger-subtle", "bg-danger-subtle", "bg-opacity-10");
              } else {
                r.classList.remove("border-danger-subtle", "bg-danger-subtle", "bg-opacity-10");
              }
              totalMarks += finalVal;
              count++;
            }
          }
        });
        if (count === 0) return null;
        return {
          score: Math.round((totalMarks / count) * 100) / 100,
          total: totalMarks,
          count: count,
          backlogs: termBacklogs,
          hasRecheck: hasRecheck,
          hasRemedialCleared: hasRemedialCleared,
          system: "percentage"
        };
      } else {
        let totalEarnedPoints = 0;
        let totalCredits = 0;
        const univId = univSelect ? univSelect.value : "gtu";
        const gradeOptions = getGradeOptionsForUniversity(univId);
        const gradeMap = {};
        gradeOptions.forEach(g => { gradeMap[g.code] = g.points; });

        rows.forEach(r => {
          const creditSelect = r.querySelector("select[name='subject_credits[]']");
          const theorySelect = r.querySelector("select[name='subject_grades[]']");
          const practicalSelect = r.querySelector("select[name='subject_practical_grades[]']");
          const statusSelect = r.querySelector("select[name='subject_statuses[]']");

          const cr = creditSelect ? (parseFloat(creditSelect.value) || 4.0) : 4.0;
          const thGrade = theorySelect ? theorySelect.value : "";
          const prGrade = practicalSelect ? practicalSelect.value : "NA";
          const status = statusSelect ? statusSelect.value : "regular";

          if (status === "recheck_applied" || status === "reassess_applied") hasRecheck = true;
          if (status === "remedial_cleared") hasRemedialCleared = true;

          const thPoint = gradeMap[thGrade] !== undefined ? gradeMap[thGrade] : 0.0;
          let subjectPoint = thPoint;

          // Backlog check: if fail in theory or remedial pending
          if (thGrade === "FF" || status === "remedial_pending") {
            subjectPoint = 0.0;
            termBacklogs++;
            r.classList.add("border-danger", "bg-danger-subtle", "bg-opacity-10");
          } else {
            r.classList.remove("border-danger", "bg-danger-subtle", "bg-opacity-10");
            if (prGrade && prGrade !== "NA" && gradeMap[prGrade] !== undefined) {
              const prPoint = gradeMap[prGrade];
              if (prGrade === "FF") {
                subjectPoint = 0.0;
                termBacklogs++;
                r.classList.add("border-danger", "bg-danger-subtle", "bg-opacity-10");
              } else {
                subjectPoint = (thPoint * 0.70) + (prPoint * 0.30);
              }
            }
          }

          totalEarnedPoints += (subjectPoint * cr);
          totalCredits += cr;
        });

        if (totalCredits === 0) return null;
        const spi = Math.round((totalEarnedPoints / totalCredits) * 100) / 100;
        return {
          score: spi,
          earnedPoints: Math.round(totalEarnedPoints * 100) / 100,
          credits: totalCredits,
          backlogs: termBacklogs,
          hasRecheck: hasRecheck,
          hasRemedialCleared: hasRemedialCleared,
          system: "spi"
        };
      }
    }

    const t1Res = calculateContainer(term1Container);
    const t2Res = calculateContainer(term2Container);

    const t1Input = document.querySelector("input[name='term1_score']");
    const t2Input = document.querySelector("input[name='term2_score']");
    const t1Backlogs = document.querySelector("input[name='term1_backlogs']");
    const t2Backlogs = document.querySelector("input[name='term2_backlogs']");

    const t1Badge = document.getElementById("t1_live_calc_badge");
    const t2Badge = document.getElementById("t2_live_calc_badge");

    if (t1Res) {
      if (t1Input) t1Input.value = t1Res.score;
      if (t1Backlogs) t1Backlogs.value = t1Res.backlogs;
      if (t1Badge) {
        if (t1Res.system === "spi") {
          const badgeClass = t1Res.backlogs > 0 ? "bg-warning text-dark border" : "bg-primary text-white";
          t1Badge.innerHTML = `<span class="badge ${badgeClass} shadow-sm"><i class="bi bi-calculator me-1"></i> Live SPI: <strong>${t1Res.score}</strong> (${t1Res.credits} Cr • ${t1Res.earnedPoints} Pts${t1Res.backlogs > 0 ? ' • ' + t1Res.backlogs + ' Backlog' : ''})</span>`;
        } else {
          t1Badge.innerHTML = `<span class="badge bg-primary text-white shadow-sm"><i class="bi bi-calculator me-1"></i> Live Mean: <strong>${t1Res.score}%</strong></span>`;
        }
      }
    }

    if (t2Res) {
      if (t2Input) t2Input.value = t2Res.score;
      if (t2Backlogs) t2Backlogs.value = t2Res.backlogs;
      if (t2Badge) {
        if (t2Res.system === "spi") {
          const badgeClass = t2Res.backlogs > 0 ? "bg-warning text-dark border" : "bg-success text-white";
          t2Badge.innerHTML = `<span class="badge ${badgeClass} shadow-sm"><i class="bi bi-calculator me-1"></i> Live SPI: <strong>${t2Res.score}</strong> (${t2Res.credits} Cr • ${t2Res.earnedPoints} Pts${t2Res.backlogs > 0 ? ' • ' + t2Res.backlogs + ' Backlog' : ''})</span>`;
        } else {
          t2Badge.innerHTML = `<span class="badge bg-success text-white shadow-sm"><i class="bi bi-calculator me-1"></i> Live Mean: <strong>${t2Res.score}%</strong></span>`;
        }
      }
    }

    const cpiBadge = document.getElementById("cumulative_cpi_live_badge");
    if (cpiBadge) {
      if (t1Res && t2Res && t1Res.system === "spi" && t2Res.system === "spi") {
        const totalPts = Math.round((t1Res.earnedPoints + t2Res.earnedPoints) * 100) / 100;
        const totalCr = t1Res.credits + t2Res.credits;
        const cpi = totalCr > 0 ? (Math.round((totalPts / totalCr) * 100) / 100) : 0;
        const totalBacklogs = t1Res.backlogs + t2Res.backlogs;
        cpiBadge.innerHTML = `
          <div class="alert ${totalBacklogs > 0 ? 'alert-warning' : 'alert-info'} border-0 shadow-sm py-2.5 px-3 small d-flex flex-wrap justify-content-between align-items-center gap-2 mb-0 rounded-3">
            <span><i class="bi bi-award-fill ${totalBacklogs > 0 ? 'text-warning-emphasis' : 'text-warning'} me-1.5 fs-6"></i> <strong>Official Cumulative CPI / CGPA: ${cpi.toFixed(2)}</strong> (Total Earned Points: ${totalPts.toFixed(1)} / Total Credits: ${totalCr}${totalBacklogs > 0 ? ' • Active Backlogs: ' + totalBacklogs : ''})</span>
            <span class="badge ${totalBacklogs > 0 ? 'bg-danger text-white' : 'bg-primary-subtle text-primary border border-primary-subtle'} fw-bold">${totalBacklogs > 0 ? totalBacklogs + ' Backlog(s) Detected' : 'Verified GTU / GU Marksheet Calculation'}</span>
          </div>
        `;
      } else {
        cpiBadge.innerHTML = "";
      }
    }

    // Auto-sync Section 5 checkboxes based on subject statuses
    const anyRecheck = (t1Res && t1Res.hasRecheck) || (t2Res && t2Res.hasRecheck);
    const anyRemedialCleared = (t1Res && t1Res.hasRemedialCleared) || (t2Res && t2Res.hasRemedialCleared);
    const tagRecheck = document.getElementById("tag_recheck");
    const tagRemedial = document.getElementById("tag_remedial");
    if (tagRecheck && anyRecheck) tagRecheck.checked = true;
    if (tagRemedial && anyRemedialCleared) tagRemedial.checked = true;
  }

  function addSubjectRow(container, name = "", scoringSystem = "spi", termNumber = 1, currentGrade = "", currentMarks = "", currentCredits = 4, currentPractical = "NA", currentStatus = "regular", subjectCode = "") {
    if (!container) return;
    const rowId = "sub_" + Math.random().toString(36).substr(2, 9);
    const div = document.createElement("div");
    div.className = "subject-item-box";
    div.id = rowId;

    let cleanName = name;
    let credits = parseInt(currentCredits) || 4;
    const creditMatch = name.match(/\((\d+)\s*Credits?\)/i);
    if (creditMatch) {
      credits = parseInt(creditMatch[1]);
      cleanName = name.replace(/\(\d+\s*Credits?\)/i, '').trim();
    }

    const isPct = scoringSystem === "percentage";
    const univId = univSelect ? univSelect.value : "gtu";
    const gradeOptions = getGradeOptionsForUniversity(univId);
    const examStatus = currentStatus || "regular";

    const isProjectOrLab = /project|practical|lab|workshop|seminar|thesis|internship|પ્રાયોગિક|પ્રોજેક્ટ/i.test(name);
    let practicalGrade = currentPractical;
    if ((!practicalGrade || practicalGrade === "NA") && isProjectOrLab && currentGrade) {
      practicalGrade = currentGrade;
    } else if (!practicalGrade) {
      practicalGrade = isProjectOrLab ? (univId === "gu" ? "O" : "BB") : "NA";
    }

    // Language-aware clean labels for Exam Status
    const curLang = localStorage.getItem("scoreahead_lang") || "en";
    const statusLabels = {
      en: {
        regular: "Regular Pass (1st Attempt)",
        recheck: "Re-check Applied (Under Appeal)",
        reassess: "Re-assessment Applied (Under Appeal)",
        remedial_pass: "Cleared in Remedial (ATKT Pass)",
        remedial_due: "Remedial / ATKT Due (Pending Backlog)"
      },
      gu: {
        regular: "નિયમિત પાસ (પ્રથમ પ્રયાસ)",
        recheck: "રી-ચેકિંગ અરજી (વિચારણા હેઠળ)",
        reassess: "રી-એસેસમેન્ટ અરજી (વિચારણા હેઠળ)",
        remedial_pass: "પૂરક પરીક્ષા પાસ (ATKT મુક્ત)",
        remedial_due: "પૂરક પરીક્ષા બાકી (બેકલોગ)"
      },
      hi: {
        regular: "नियमित पास (प्रथम प्रयास)",
        recheck: "री-चेकिंग आवेदन (प्रक्रियाधीन)",
        reassess: "पुनर्मूल्यांकन आवेदन (प्रक्रियाधीन)",
        remedial_pass: "पूरक परीक्षा पास (ATKT मुक्त)",
        remedial_due: "पूरक परीक्षा बाकी (बैकलॉग)"
      }
    };
    const st = statusLabels[curLang] || statusLabels.en;

    // Build Theory select options
    let theoryOptionsHtml = "";
    gradeOptions.forEach(opt => {
      const isSelected = currentGrade ? (opt.code === currentGrade) : (opt.code === "AB" || opt.code === "A+" || opt.code === "B1");
      theoryOptionsHtml += `<option value="${opt.code}" ${isSelected ? "selected" : ""}>${opt.code} (${opt.points})</option>`;
    });

    // Build Practical select options
    let practicalOptionsHtml = "";
    gradeOptions.forEach(opt => {
      const isSelected = practicalGrade === opt.code;
      practicalOptionsHtml += `<option value="${opt.code}" ${isSelected ? "selected" : ""}>${opt.code} (${opt.points})</option>`;
    });

    div.innerHTML = `
      <input type="hidden" name="subject_terms[]" value="${termNumber}">
      <div class="subject-card-heading">
        <div class="subject-card-title-wrap">
          <div class="subject-code-line">
            ${subjectCode ? `<span>${subjectCode}</span>` : '<span>Subject details</span>'}
            ${isProjectOrLab ? `<span class="subject-lab-tag" title="Practical / Project Subject"><i class="bi bi-laptop"></i> Lab</span>` : ''}
          </div>
          <input type="text" name="subject_names[]" class="form-control form-control-modern fw-semibold subject-name-input" value="${cleanName.replace(/"/g, '&quot;')}" placeholder="Subject name (e.g. Programming with C)" required>
        </div>
        <div class="subject-card-actions">
          <select name="subject_credits[]" class="form-select form-select-sm form-select-modern subject-credit-select" title="Catalog credits are fixed" disabled>
            <option value="6" ${credits === 6 ? "selected" : ""}>6 Credits</option>
            <option value="5" ${credits === 5 ? "selected" : ""}>5 Credits</option>
            <option value="4" ${credits === 4 ? "selected" : ""}>4 Credits</option>
            <option value="3" ${credits === 3 ? "selected" : ""}>3 Credits</option>
            <option value="2" ${credits === 2 ? "selected" : ""}>2 Credits</option>
            <option value="1" ${credits === 1 ? "selected" : ""}>1 Credit</option>
          </select>
          <button type="button" class="btn btn-sm border-0 subject-remove-btn" onclick="document.getElementById('${rowId}').remove(); window.recalcScores();" title="Remove subject" aria-label="Remove subject">
            <i class="bi bi-trash3"></i>
          </button>
        </div>
      </div>

      <div class="subject-fields-grid">
        ${isPct ? `
          <div class="subject-field">
            <label class="subject-field-label"><i class="bi bi-journal-text"></i>Theory marks <span class="text-muted fw-normal">/ 100</span></label>
            <input type="number" step="0.5" min="0" max="100" name="subject_scores[]" class="form-control form-control-modern" value="${currentMarks}" placeholder="Enter theory marks" required>
          </div>
          <div class="subject-field is-practical">
            <label class="subject-field-label"><i class="bi bi-flask"></i>Practical marks <span class="text-muted fw-normal">/ 100</span></label>
            <input type="number" step="0.5" min="0" max="100" name="subject_practical_scores[]" class="form-control form-control-modern" value="${currentPractical && currentPractical !== 'NA' ? currentPractical : ''}" placeholder="${isProjectOrLab ? 'Enter lab marks' : 'Optional'}">
          </div>
        ` : `
          <div class="subject-field">
            <label class="subject-field-label"><i class="bi bi-journal-text"></i>Theory grade</label>
            <select name="subject_grades[]" class="form-select form-select-modern fw-semibold" title="Theory grade">
              ${theoryOptionsHtml}
            </select>
          </div>
          <div class="subject-field is-practical">
            <label class="subject-field-label"><i class="bi bi-flask"></i>Practical / lab grade</label>
            <select name="subject_practical_grades[]" class="form-select form-select-modern" title="Practical / lab grade">
              <option value="NA" ${practicalGrade === "NA" ? "selected" : ""}>No Lab</option>
              ${practicalOptionsHtml}
            </select>
          </div>
        `}
      </div>

      <div class="subject-field subject-status-field">
        <label class="subject-field-label"><i class="bi bi-shield-check"></i>Exam status</label>
        <select name="subject_statuses[]" class="form-select form-select-modern text-dark fw-medium" title="Exam attempt status">
              <option value="regular" ${examStatus === "regular" ? "selected" : ""}>${st.regular}</option>
              <option value="recheck_applied" ${examStatus === "recheck_applied" ? "selected" : ""}>${st.recheck}</option>
              <option value="reassess_applied" ${examStatus === "reassess_applied" ? "selected" : ""}>${st.reassess}</option>
              <option value="remedial_cleared" ${examStatus === "remedial_cleared" ? "selected" : ""}>${st.remedial_pass}</option>
              <option value="remedial_pending" ${examStatus === "remedial_pending" ? "selected" : ""}>${st.remedial_due}</option>
        </select>
      </div>
    `;

    // Smart two-way synchronization between Grade and Exam Status
    const theorySelect = div.querySelector("select[name='subject_grades[]']");
    const statusSelect = div.querySelector("select[name='subject_statuses[]']");

    if (theorySelect && statusSelect) {
      theorySelect.addEventListener("change", function () {
        if (this.value === "FF") {
          statusSelect.value = "remedial_pending";
        } else if (statusSelect.value === "remedial_pending") {
          statusSelect.value = "regular";
        }
        recalculateTermScores();
      });

      statusSelect.addEventListener("change", function () {
        if (this.value === "remedial_pending" && theorySelect.value !== "FF") {
          theorySelect.value = "FF";
        } else if (this.value === "regular" && theorySelect.value === "FF") {
          theorySelect.value = "DD";
        }
        recalculateTermScores();
      });
    }

    // Listen to changes in this row to recalculate live scores
    div.querySelectorAll("select, input").forEach(el => {
      el.addEventListener("change", recalculateTermScores);
      el.addEventListener("input", recalculateTermScores);
    });

    container.appendChild(div);
  }

  // Fill the previous/current semester columns from the server's semester catalog.
  window.renderSemesterSubjectLists = function (previousSubjects, currentSubjects, selectedSemester) {
    if (!term1Container || !term2Container) return;
    const scoring = getLevelConfig(levelSelect.value).scoring_system;
    const saved = currentRecord.subjects || [];
    const levelId = levelSelect.value;
    const sem = Number(selectedSemester);

    let lowerDisplayed = null;
    let upperDisplayed = null;
    if (levelId === "school") {
      lowerDisplayed = sem > 1 ? sem - 1 : null;
      upperDisplayed = sem || null;
    } else if (sem >= 3) {
      lowerDisplayed = sem - 2;
      upperDisplayed = sem - 1;
    } else if (sem === 2) {
      lowerDisplayed = 1;
      upperDisplayed = null;
    } else {
      lowerDisplayed = null;
      upperDisplayed = null;
    }

    const savedTerm2 = (currentRecord.term2_name || "").match(/Semester\s+(\d+)/);
    const savedTerm1 = (currentRecord.term1_name || "").match(/Semester\s+(\d+)/);
    const savedUpper = savedTerm2 ? Number(savedTerm2[1]) : null;
    const savedLower = savedTerm1 ? Number(savedTerm1[1]) : null;
    const pairMatchesSaved = (
      (upperDisplayed != null && savedUpper != null && savedUpper === upperDisplayed) ||
      (upperDisplayed == null && lowerDisplayed != null && savedLower != null && savedLower === lowerDisplayed && savedUpper == null)
    );
    const lowerMatchesSavedUpper = savedUpper != null && lowerDisplayed != null && savedUpper === lowerDisplayed && !pairMatchesSaved;

    function savedSubject(subject, previous) {
      if (pairMatchesSaved) {
        return saved.find(item => (item.code && item.code === subject.code) || item.name === subject.name) || null;
      }
      if (lowerMatchesSavedUpper && previous) {
        // Previous displayed semester equals saved upper semester (term 2 in saved record).
        return saved.find(item => item.term === 2 && ((item.code && item.code === subject.code) || item.name === subject.name)) || null;
      }
      return null;
    }

    term1Container.replaceChildren();
    term2Container.replaceChildren();
    (previousSubjects || []).forEach(subject => {
      const old = savedSubject(subject, true) || {};
      addSubjectRow(term1Container, subject.name, scoring, 1, old.theory_grade || old.grade || "",
        old.marks ?? "", subject.credits || 4, old.practical_grade || "NA", old.status || "regular", subject.code);
    });
    (currentSubjects || []).forEach(subject => {
      const old = savedSubject(subject, false) || {};
      addSubjectRow(term2Container, subject.name, scoring, 2, old.theory_grade || old.grade || "",
        old.marks ?? "", subject.credits || 4, old.practical_grade || "NA", old.status || "regular", subject.code);
    });

    if (lowerMatchesSavedUpper) {
      const oldScore = document.querySelector("input[name='term2_score']");
      const oldAttendance = document.querySelector("input[name='term2_attendance']");
      const oldBacklogs = document.querySelector("input[name='term2_backlogs']");
      const previousScore = document.querySelector("input[name='term1_score']");
      const previousAttendance = document.querySelector("input[name='term1_attendance']");
      const previousBacklogs = document.querySelector("input[name='term1_backlogs']");
      if (oldScore && previousScore) previousScore.value = oldScore.value;
      if (oldAttendance && previousAttendance) previousAttendance.value = oldAttendance.value;
      if (oldBacklogs && previousBacklogs) previousBacklogs.value = oldBacklogs.value;
    }
    if (!pairMatchesSaved && !lowerMatchesSavedUpper) {
      // New upper semester context: keep attendance sensible by default.
      const currentAttendance = document.querySelector("input[name='term2_attendance']");
      if (currentAttendance) currentAttendance.value = "85";
    } else if (!pairMatchesSaved && lowerMatchesSavedUpper) {
      const currentAttendance = document.querySelector("input[name='term2_attendance']");
      if (currentAttendance) currentAttendance.value = "85";
    }

    if (!currentSubjects || currentSubjects.length === 0) {
      addSubjectRow(term2Container, "", scoring, 2);
    }
    recalculateTermScores();
  };

  // Smart Auto-Fill for Current University / Course (Zero UI Clutter)
  window.autoFillCurrentSample = function() {
    const univId = univSelect ? univSelect.value : 'gtu';
    const courseId = courseSelect ? courseSelect.value : '';
    if (univId === 'gtu') {
      if (courseId && courseId.includes('btech')) {
        window.loadRealMarksheetSample('gtu_btech');
      } else {
        window.loadRealMarksheetSample('gtu_mca');
      }
    } else if (univId === 'gu') {
      if (courseId === 'gu_bca') {
        window.loadRealMarksheetSample('gu_bca');
      } else {
        window.loadRealMarksheetSample('gu_ma');
      }
    } else {
      window.loadRealMarksheetSample('gseb_12th');
    }
  };

  // 1-Click Real Marksheet Loader
  window.loadRealMarksheetSample = function(sampleType) {
    if (typeof window.selectSemesterValue === "function") {
      window.selectSemesterValue(sampleType === "gseb_12th" ? "2" : "3");
    }
    const curMed = mediumSelect ? mediumSelect.value : 'english';
    if (sampleType === 'gtu_mca') {
      if (univSelect) univSelect.value = 'gtu';
      levelSelect.value = 'college_pg';
      updateCourses(false);
      courseSelect.value = 'gtu_mca';
      updateTermsAndStreams(false);
      if (streamSelect) {
        streamSelect.value = (curMed === 'gujarati') ? 'gtu_mca_gu' : 'gtu_mca_en';
        if (streamSelect.selectedIndex === -1) streamSelect.selectedIndex = 0;
      }
      updateUniversityBadge();

      let s1 = [];
      let s2 = [];
      if (curMed === 'gujarati') {
        s1 = [
          { name: "MC01094011 - સી પ્રોગ્રામિંગ (Programming with C)", term: 1, credits: 5, theory_grade: "AB", practical_grade: "NA" },
          { name: "MC01094021 - કોમ્પ્યુટર ઓર્ગેનાઈઝેશનના પાયા (FCO)", term: 1, credits: 3, theory_grade: "BB", practical_grade: "NA" },
          { name: "MC01094031 - રિલેશનલ ડેટાબેઝ મેનેજમેન્ટ સિસ્ટમ (RDBMS)", term: 1, credits: 4, theory_grade: "BB", practical_grade: "NA" },
          { name: "MC01094041 - ઓબ્જેક્ટ ઓરિએન્ટેડ પ્રોગ્રામિંગ જાવા (Java OOP)", term: 1, credits: 4, theory_grade: "BB", practical_grade: "NA" },
          { name: "MC01094051 - વેબ ટેકનોલોજી પ્રોજેક્ટ (Web Tech Project)", term: 1, credits: 4, theory_grade: "BB", practical_grade: "BB" }
        ];
        s2 = [
          { name: "MC02094011 - સી દ્વારા ડેટા સ્ટ્રક્ચર (Data Structure using C)", term: 2, credits: 4, theory_grade: "AB", practical_grade: "NA" },
          { name: "MC02094021 - ઓપરેટિંગ સિસ્ટમ (Operating System)", term: 2, credits: 4, theory_grade: "AB", practical_grade: "NA" },
          { name: "MC02094031 - કોમ્પ્યુટર નેટવર્કિંગ (Computer Networking)", term: 2, credits: 4, theory_grade: "BB", practical_grade: "NA" },
          { name: "MC02094041 - ફુલ સ્ટેક વેબ ડેવલપમેન્ટ (Full Stack Web Dev)", term: 2, credits: 4, theory_grade: "BB", practical_grade: "NA" },
          { name: "MC02094051 - પાયથોન પ્રોગ્રામિંગ (Programming with Python)", term: 2, credits: 4, theory_grade: "BB", practical_grade: "NA" },
          { name: "MC02094061 - ભારતીય જ્ઞાન પ્રણાલી (Indian Knowledge System)", term: 2, credits: 2, theory_grade: "BC", practical_grade: "NA" }
        ];
      } else {
        s1 = [
          { name: "MC01094011 - Programming with C", term: 1, credits: 5, theory_grade: "AB", practical_grade: "NA" },
          { name: "MC01094021 - Fundamental of Computer Organization", term: 1, credits: 3, theory_grade: "BB", practical_grade: "NA" },
          { name: "MC01094031 - Relational Database Management Systems", term: 1, credits: 4, theory_grade: "BB", practical_grade: "NA" },
          { name: "MC01094041 - Object Oriented Programming using JAVA", term: 1, credits: 4, theory_grade: "BB", practical_grade: "NA" },
          { name: "MC01094051 - Web Technology Project", term: 1, credits: 4, theory_grade: "BB", practical_grade: "BB" }
        ];
        s2 = [
          { name: "MC02094011 - Data Structure using C", term: 2, credits: 4, theory_grade: "AB", practical_grade: "NA" },
          { name: "MC02094021 - Operating System", term: 2, credits: 4, theory_grade: "AB", practical_grade: "NA" },
          { name: "MC02094031 - Computer Networking", term: 2, credits: 4, theory_grade: "BB", practical_grade: "NA" },
          { name: "MC02094041 - Full Stack Development", term: 2, credits: 4, theory_grade: "BB", practical_grade: "NA" },
          { name: "MC02094051 - Programming with Python", term: 2, credits: 4, theory_grade: "BB", practical_grade: "NA" },
          { name: "MC02094061 - Indian Knowledge System", term: 2, credits: 2, theory_grade: "BC", practical_grade: "NA" }
        ];
      }
      restoreSavedSubjects([...s1, ...s2], 'spi');

      const a1 = document.querySelector("input[name='term1_attendance']");
      const b1 = document.querySelector("input[name='term1_backlogs']");
      const a2 = document.querySelector("input[name='term2_attendance']");
      const b2 = document.querySelector("input[name='term2_backlogs']");
      if (a1) a1.value = "88.0";
      if (b1) b1.value = "0";
      if (a2) a2.value = "90.0";
      if (b2) b2.value = "0";

      recalculateTermScores();
    } else if (sampleType === 'gu_bca') {
      if (univSelect) univSelect.value = 'gu';
      levelSelect.value = 'college_ug';
      updateCourses(false);
      courseSelect.value = 'gu_bca';
      updateTermsAndStreams(false);
      if (streamSelect) {
        streamSelect.value = (curMed === 'gujarati') ? 'gu_bca_gu' : 'gu_bca_en';
        if (streamSelect.selectedIndex === -1) streamSelect.selectedIndex = 0;
      }
      updateUniversityBadge();

      let s3 = [];
      let s4 = [];
      if (curMed === 'gujarati') {
        s3 = [
          { name: "CC201 - એડવાન્સ્ડ સી પ્રોગ્રામિંગ", term: 1, credits: 3, theory_grade: "A+", practical_grade: "NA" },
          { name: "CC202 - વેબ ડિઝાઇનિંગ અને ક્લાયન્ટ સ્ક્રિપ્ટીંગ", term: 1, credits: 3, theory_grade: "A+", practical_grade: "NA" },
          { name: "CC203 - ડેટાબેઝ મેનેજમેન્ટ સિસ્ટમ", term: 1, credits: 3, theory_grade: "A", practical_grade: "NA" },
          { name: "CC204 - સોફ્ટવેર એન્જિનિયરિંગના સિદ્ધાંતો", term: 1, credits: 3, theory_grade: "A", practical_grade: "NA" },
          { name: "CC205 - પ્રાયોગિક: એડવાન્સ્ડ સી પ્રેક્ટિકલ", term: 1, credits: 3, theory_grade: "O", practical_grade: "O" },
          { name: "CC206 - પ્રાયોગિક: વેબ અને ડીબીએમએસ", term: 1, credits: 3, theory_grade: "O", practical_grade: "O" }
        ];
        s4 = [
          { name: "CC208 - ડેટાબેઝ મેનેજમેન્ટ સિસ્ટમ-૨", term: 2, credits: 3, theory_grade: "O", practical_grade: "NA" },
          { name: "CC209 - સિસ્ટમ એનાલિસિસ અને ગુણવત્તા ચકાસણી", term: 2, credits: 3, theory_grade: "O", practical_grade: "NA" },
          { name: "CC210 - કોર જાવા પ્રોગ્રામિંગ", term: 2, credits: 3, theory_grade: "O", practical_grade: "NA" },
          { name: "CC211 - ઈ-કોમર્સ ટેકનોલોજી", term: 2, credits: 3, theory_grade: "O", practical_grade: "NA" },
          { name: "CC212 - પ્રાયોગિક: ડીબીએમએસ-૨ પ્રેક્ટિકલ", term: 2, credits: 3, theory_grade: "B+", practical_grade: "B+" },
          { name: "CC213 - પ્રાયોગિક: વિઝ્યુઅલ અને વિન્ડોઝ પ્રોગ્રામિંગ", term: 2, credits: 3, theory_grade: "O+", practical_grade: "O+" },
          { name: "CC214 - પ્રાયોગિક: કોર જાવા પ્રેક્ટિકલ", term: 2, credits: 3, theory_grade: "O+", practical_grade: "O+" },
          { name: "FC202 - ફાઉન્ડેશન અભ્યાસક્રમ", term: 2, credits: 2, theory_grade: "O", practical_grade: "NA" },
          { name: "EC202 - વૈકલ્પિક વિષય", term: 2, credits: 2, theory_grade: "O", practical_grade: "NA" }
        ];
      } else {
        s3 = [
          { name: "CC201 - Advanced C Programming", term: 1, credits: 3, theory_grade: "A+", practical_grade: "NA" },
          { name: "CC202 - Web Designing & Client Scripting", term: 1, credits: 3, theory_grade: "A+", practical_grade: "NA" },
          { name: "CC203 - Database Management System", term: 1, credits: 3, theory_grade: "A", practical_grade: "NA" },
          { name: "CC204 - Software Engineering Fundamentals", term: 1, credits: 3, theory_grade: "A", practical_grade: "NA" },
          { name: "CC205 - Practicals-Advanced C", term: 1, credits: 3, theory_grade: "O", practical_grade: "O" },
          { name: "CC206 - Practicals-Web & DBMS", term: 1, credits: 3, theory_grade: "O", practical_grade: "O" }
        ];
        s4 = [
          { name: "CC208 - Data Base Management System-II", term: 2, credits: 3, theory_grade: "O", practical_grade: "NA" },
          { name: "CC209 - System Analysis, QA & Testing", term: 2, credits: 3, theory_grade: "O", practical_grade: "NA" },
          { name: "CC210 - Core Java", term: 2, credits: 3, theory_grade: "O", practical_grade: "NA" },
          { name: "CC211 - E-Commerce", term: 2, credits: 3, theory_grade: "O", practical_grade: "NA" },
          { name: "CC212 - Practicals-DBMS-II", term: 2, credits: 3, theory_grade: "B+", practical_grade: "B+" },
          { name: "CC213 - Practicals-Visual & Windows Prog.", term: 2, credits: 3, theory_grade: "O+", practical_grade: "O+" },
          { name: "CC214 - Practicals-Core Java", term: 2, credits: 3, theory_grade: "O+", practical_grade: "O+" },
          { name: "FC202 - Foundation Course", term: 2, credits: 2, theory_grade: "O", practical_grade: "NA" },
          { name: "EC202 - Elective Course", term: 2, credits: 2, theory_grade: "O", practical_grade: "NA" }
        ];
      }
      restoreSavedSubjects([...s3, ...s4], 'spi');

      const a1 = document.querySelector("input[name='term1_attendance']");
      const b1 = document.querySelector("input[name='term1_backlogs']");
      const a2 = document.querySelector("input[name='term2_attendance']");
      const b2 = document.querySelector("input[name='term2_backlogs']");
      if (a1) a1.value = "85.0";
      if (b1) b1.value = "0";
      if (a2) a2.value = "87.0";
      if (b2) b2.value = "0";

      recalculateTermScores();
    } else if (sampleType === 'gseb_12th') {
      if (univSelect) univSelect.value = 'other';
      levelSelect.value = 'school';
      updateCourses(false);
      courseSelect.value = 'class_12';

      const curMed = mediumSelect ? mediumSelect.value : 'gujarati';
      if (mediumSelect) mediumSelect.value = curMed;
      updateTermsAndStreams(false);

      if (streamSelect) {
        if (curMed === 'gujarati') {
          streamSelect.value = 'gseb_commerce_gu';
        } else {
          streamSelect.value = 'gseb_commerce_en';
        }
      }
      updateUniversityBadge();

      let s1 = [];
      let s2 = [];
      if (curMed === 'gujarati') {
        s1 = [
          { name: "001 ગુજરાતી (FL)", term: 1, marks: 68 },
          { name: "013 અંગ્રેજી (SL)", term: 1, marks: 66 },
          { name: "022 અર્થશાસ્ત્ર (Economics)", term: 1, marks: 76 },
          { name: "046 વાણિજ્ય વ્યવસ્થા અને સંચાલન (B.A.)", term: 1, marks: 84 }
        ];
        s2 = [
          { name: "135 આંકડાશાસ્ત્ર (Statistics)", term: 2, marks: 78 },
          { name: "154 નામાનાં મૂળતત્ત્વો (Accounts)", term: 2, marks: 81 },
          { name: "337 સેક્રેટરીયલ પ્રેક્ટિસ (SPCC)", term: 2, marks: 75 }
        ];
      } else {
        s1 = [
          { name: "004 English (FL)", term: 1, marks: 72 },
          { name: "001 Gujarati (SL)", term: 1, marks: 68 },
          { name: "022 Economics", term: 1, marks: 78 },
          { name: "046 Organization of Commerce (B.A.)", term: 1, marks: 82 }
        ];
        s2 = [
          { name: "135 Statistics", term: 2, marks: 80 },
          { name: "154 Elements of Accounts", term: 2, marks: 83 },
          { name: "337 Secretarial Practice (SPCC)", term: 2, marks: 76 }
        ];
      }
      restoreSavedSubjects([...s1, ...s2], 'percentage');

      const a1 = document.querySelector("input[name='term1_attendance']");
      const b1 = document.querySelector("input[name='term1_backlogs']");
      const a2 = document.querySelector("input[name='term2_attendance']");
      const b2 = document.querySelector("input[name='term2_backlogs']");
      if (a1) a1.value = "92.0";
      if (b1) b1.value = "0";
      if (a2) a2.value = "92.0";
      if (b2) b2.value = "0";

      recalculateTermScores();
    } else if (sampleType === 'gu_ma') {
      if (univSelect) univSelect.value = 'gu';
      updateEducationLevels('gu', false);
      levelSelect.value = 'college_pg';
      updateCourses(false);
      courseSelect.value = 'gu_ma';
      updateTermsAndStreams(false);
      const curMed = mediumSelect ? mediumSelect.value : 'english';
      if (streamSelect) {
        if (curMed === 'gujarati') {
          streamSelect.value = 'gu_ma_psych_gu';
        } else if (curMed === 'hindi') {
          streamSelect.value = 'gu_ma_psych_hi';
        } else {
          streamSelect.value = 'gu_ma_psych_en';
        }
        if (streamSelect.selectedIndex === -1) streamSelect.selectedIndex = 0;
      }
      updateUniversityBadge();

      let s_ma1 = [];
      let s_ma2 = [];
      if (curMed === 'gujarati') {
        s_ma1 = [
          { name: "સંજ્ઞાનાત્મક પ્રક્રિયાઓ અને પ્રાયોગિક મનોવિજ્ઞાન", term: 1, credits: 4, theory_grade: "A+", practical_grade: "NA" },
          { name: "મનોવૈજ્ઞાનિક સંશોધન પદ્ધતિ અને આંકડાશાસ્ત્ર", term: 1, credits: 4, theory_grade: "A+", practical_grade: "NA" },
          { name: "અદ્યતન મનોવૈજ્ઞાનિક કસોટીઓ અને પ્રાયોગિક મૂલ્યાંકન", term: 1, credits: 4, theory_grade: "O", practical_grade: "O" },
          { name: "વ્યક્તિત્વ સિદ્ધાંત અને મનોરોગશાસ્ત્ર", term: 1, credits: 4, theory_grade: "A", practical_grade: "NA" },
          { name: "પ્રાયોગિક મનોવિજ્ઞાન લેબ વર્ક", term: 1, credits: 4, theory_grade: "O+", practical_grade: "O+" }
        ];
        s_ma2 = [
          { name: "નૈદાનિક મનોવિજ્ઞાન અને કાઉન્સેલિંગ કૌશલ્ય", term: 2, credits: 4, theory_grade: "A+", practical_grade: "NA" },
          { name: "સામાજિક મનોવિજ્ઞાન અને માનવ સંબંધો", term: 2, credits: 4, theory_grade: "A+", practical_grade: "NA" },
          { name: "સ્વાસ્થ્ય અને હકારાત્મક મનોવિજ્ઞાન", term: 2, credits: 4, theory_grade: "A", practical_grade: "NA" },
          { name: "મનોરોગ નિદાન અને સાયકોથેરાપી", term: 2, credits: 4, theory_grade: "A+", practical_grade: "A+" },
          { name: "મનોવૈજ્ઞાનિક ફિલ્ડ પ્રેક્ટિકમ અને પ્રોજેક્ટ વર્ક", term: 2, credits: 4, theory_grade: "O+", practical_grade: "O+" }
        ];
      } else if (curMed === 'hindi') {
        s_ma1 = [
          { name: "संज्ञानात्मक प्रक्रियाएं एवं प्रायोगिक मनोविज्ञान", term: 1, credits: 4, theory_grade: "A+", practical_grade: "NA" },
          { name: "मनोवैज्ञानिक अनुसंधान विधियां एवं सांख्यिकी", term: 1, credits: 4, theory_grade: "A+", practical_grade: "NA" },
          { name: "उन्नत मनोवैज्ञानिक परीक्षण एवं मूल्यांकन", term: 1, credits: 4, theory_grade: "O", practical_grade: "O" },
          { name: "व्यक्तित्व सिद्धांत एवं मनोविकृति विज्ञान", term: 1, credits: 4, theory_grade: "A", practical_grade: "NA" },
          { name: "प्रायोगिक मनोविज्ञान प्रयोगशाला कार्य", term: 1, credits: 4, theory_grade: "O+", practical_grade: "O+" }
        ];
        s_ma2 = [
          { name: "नैदानिक मनोविज्ञान एवं परामर्श कौशल", term: 2, credits: 4, theory_grade: "A+", practical_grade: "NA" },
          { name: "सामाजिक मनोविज्ञान एवं समूह गतिशीलता", term: 2, credits: 4, theory_grade: "A+", practical_grade: "NA" },
          { name: "स्वास्थ्य एवं सकारात्मक मनोविज्ञान", term: 2, credits: 4, theory_grade: "A", practical_grade: "NA" },
          { name: "मनोवैज्ञानिक निदान एवं मनोचिकित्सा", term: 2, credits: 4, theory_grade: "A+", practical_grade: "A+" },
          { name: "मनोवैज्ञानिक फील्ड प्रोजेक्ट एवं लघु शोध", term: 2, credits: 4, theory_grade: "O+", practical_grade: "O+" }
        ];
      } else {
        s_ma1 = [
          { name: "Cognitive Processes & Experimental Psychology", term: 1, credits: 4, theory_grade: "A+", practical_grade: "NA" },
          { name: "Research Methodology & Psychological Statistics", term: 1, credits: 4, theory_grade: "A+", practical_grade: "NA" },
          { name: "Advanced Psychological Testing & Assessment", term: 1, credits: 4, theory_grade: "O", practical_grade: "O" },
          { name: "Personality Theories & Psychopathology", term: 1, credits: 4, theory_grade: "A", practical_grade: "NA" },
          { name: "Experimental Psychology Laboratory Practicals", term: 1, credits: 4, theory_grade: "O+", practical_grade: "O+" }
        ];
        s_ma2 = [
          { name: "Clinical Psychology & Counseling Interventions", term: 2, credits: 4, theory_grade: "A+", practical_grade: "NA" },
          { name: "Social Psychology & Group Dynamics", term: 2, credits: 4, theory_grade: "A+", practical_grade: "NA" },
          { name: "Health & Neuropsychology", term: 2, credits: 4, theory_grade: "A", practical_grade: "NA" },
          { name: "Psychodiagnostics & Therapeutic Techniques", term: 2, credits: 4, theory_grade: "A+", practical_grade: "A+" },
          { name: "Psychological Field Practicum & Master's Thesis", term: 2, credits: 4, theory_grade: "O+", practical_grade: "O+" }
        ];
      }
      restoreSavedSubjects([...s_ma1, ...s_ma2], 'spi');

      const a1 = document.querySelector("input[name='term1_attendance']");
      const b1 = document.querySelector("input[name='term1_backlogs']");
      const a2 = document.querySelector("input[name='term2_attendance']");
      const b2 = document.querySelector("input[name='term2_backlogs']");
      if (a1) a1.value = "88.0";
      if (b1) b1.value = "0";
      if (a2) a2.value = "90.0";
      if (b2) b2.value = "0";

      recalculateTermScores();
    } else if (sampleType === 'gtu_btech') {
      if (univSelect) univSelect.value = 'gtu';
      updateEducationLevels('gtu', false);
      levelSelect.value = 'college_ug';
      updateCourses(false);
      courseSelect.value = 'btech_cs';
      updateTermsAndStreams(false);
      const curMed = mediumSelect ? mediumSelect.value : 'english';
      if (streamSelect) {
        streamSelect.value = (curMed === 'gujarati') ? 'cs_core_gu' : 'cs_core_en';
        if (streamSelect.selectedIndex === -1) streamSelect.selectedIndex = 0;
      }
      updateUniversityBadge();

      let s_bt1 = [];
      let s_bt2 = [];
      if (curMed === 'gujarati') {
        s_bt1 = [
          { name: "ડેટા સ્ટ્રક્ચર્સ અને અલ્ગોરિધમ્સ (DSA)", term: 1, credits: 4, theory_grade: "AA", practical_grade: "AA" },
          { name: "ડેટાબેઝ મેનેજમેન્ટ સિસ્ટમ્સ (DBMS)", term: 1, credits: 4, theory_grade: "AB", practical_grade: "AA" },
          { name: "ડિસ્ક્રીટ મેથેમેટિક્સ (ગણિત)", term: 1, credits: 4, theory_grade: "BB", practical_grade: "NA" },
          { name: "ઓબ્જેક્ટ ઓરિએન્ટેડ પ્રોગ્રામિંગ JAVA", term: 1, credits: 4, theory_grade: "AB", practical_grade: "AB" }
        ];
        s_bt2 = [
          { name: "ઓપરેટિંગ સિસ્ટમ્સ (OS)", term: 2, credits: 4, theory_grade: "AA", practical_grade: "AA" },
          { name: "કોમ્પ્યુટર નેટવર્ક્સ (CN)", term: 2, credits: 4, theory_grade: "AB", practical_grade: "AB" },
          { name: "થિયરી ઓફ કમ્પ્યુટેશન (TOC)", term: 2, credits: 4, theory_grade: "BB", practical_grade: "NA" },
          { name: "ડિઝાઇન અને અલ્ગોરિધમ્સનું વિશ્લેષણ (DAA)", term: 2, credits: 4, theory_grade: "AA", practical_grade: "AA" }
        ];
      } else {
        s_bt1 = [
          { name: "Data Structures & Algorithms", term: 1, credits: 4, theory_grade: "AA", practical_grade: "AA" },
          { name: "Database Management Systems", term: 1, credits: 4, theory_grade: "AB", practical_grade: "AA" },
          { name: "Discrete Mathematics", term: 1, credits: 4, theory_grade: "BB", practical_grade: "NA" },
          { name: "Object Oriented Programming (JAVA/C++)", term: 1, credits: 4, theory_grade: "AB", practical_grade: "AB" }
        ];
        s_bt2 = [
          { name: "Operating Systems", term: 2, credits: 4, theory_grade: "AA", practical_grade: "AA" },
          { name: "Computer Networks", term: 2, credits: 4, theory_grade: "AB", practical_grade: "AB" },
          { name: "Theory of Computation", term: 2, credits: 4, theory_grade: "BB", practical_grade: "NA" },
          { name: "Design & Analysis of Algorithms", term: 2, credits: 4, theory_grade: "AA", practical_grade: "AA" }
        ];
      }
      restoreSavedSubjects([...s_bt1, ...s_bt2], 'spi');

      const a1 = document.querySelector("input[name='term1_attendance']");
      const b1 = document.querySelector("input[name='term1_backlogs']");
      const a2 = document.querySelector("input[name='term2_attendance']");
      const b2 = document.querySelector("input[name='term2_backlogs']");
      if (a1) a1.value = "89.0";
      if (b1) b1.value = "0";
      if (a2) a2.value = "91.0";
      if (b2) b2.value = "0";

      recalculateTermScores();
    }
  };

  // Event Listeners
  if (univSelect) {
    univSelect.addEventListener("change", function () {
      updateEducationLevels(univSelect.value, false);
      updateCourses(false);
      recalculateTermScores();
    });
  }

  levelSelect.addEventListener("change", function () {
    updateCourses(false);
    recalculateTermScores();
  });

  if (mediumSelect) {
    mediumSelect.addEventListener("change", function () {
      updateTermsAndStreams(false);
      recalculateTermScores();
    });
  }

  courseSelect.addEventListener("change", function () {
    updateTermsAndStreams(false);
    recalculateTermScores();
  });

  if (streamSelect) {
    streamSelect.addEventListener("change", function () {
      populateDefaultSubjects();
      recalculateTermScores();
    });
  }

  window.addEventListener("languageChanged", function (e) {
    updateUniversityBadge();
    recalculateTermScores();
  });

  if (addTerm1Btn) {
    addTerm1Btn.addEventListener("click", function () {
      const levelId = levelSelect.value;
      const levelCfg = getLevelConfig(levelId);
      addSubjectRow(term1Container, "", levelCfg.scoring_system, 1);
      recalculateTermScores();
    });
  }

  if (addTerm2Btn) {
    addTerm2Btn.addEventListener("click", function () {
      const levelId = levelSelect.value;
      const levelCfg = getLevelConfig(levelId);
      addSubjectRow(term2Container, "", levelCfg.scoring_system, 2);
      recalculateTermScores();
    });
  }

  // Initial populate with initialLoad = true
  if (univSelect) {
    updateEducationLevels(univSelect.value, true);
  }
  updateCourses(true);
  setTimeout(recalculateTermScores, 300);
});
