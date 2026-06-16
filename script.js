document.body.classList.add("js-ready");

// =====================================================
// Helpers
// =====================================================

function getElement(id) {
  return document.getElementById(id);
}

function setText(id, value) {
  const element = getElement(id);
  if (element) element.textContent = value;
}

function formatPercent(value) {
  return `${Number(value).toFixed(1)}%`;
}

function formatSignedPp(value) {
  const number = Number(value);
  const sign = number > 0 ? "+" : "";
  return `${sign}${number.toFixed(1)} pp`;
}

function animateTextNumber(element, finalText, duration = 700) {
  if (!element) return;

  const text = String(finalText);
  const match = text.match(/-?[\d,]+(\.\d+)?/);

  if (!match) {
    element.textContent = text;
    return;
  }

  const rawNumber = match[0];
  const target = Number(rawNumber.replace(/,/g, ""));
  const decimals = rawNumber.includes(".") ? rawNumber.split(".")[1].length : 0;
  const prefix = text.slice(0, match.index);
  const suffix = text.slice(match.index + rawNumber.length);
  const startTime = performance.now();

  function frame(now) {
    const progress = Math.min((now - startTime) / duration, 1);
    const eased = 1 - Math.pow(1 - progress, 3);
    const current = target * eased;

    const formatted = current.toLocaleString(undefined, {
      minimumFractionDigits: decimals,
      maximumFractionDigits: decimals,
    });

    element.textContent = `${prefix}${formatted}${suffix}`;

    if (progress < 1) {
      requestAnimationFrame(frame);
    } else {
      element.textContent = text;
    }
  }

  requestAnimationFrame(frame);
}

// =====================================================
// Chart notes
// =====================================================

const chartNotes = {
  "charts/r_latest_regional_unemployment_ranking.png":
    "The ranking view makes territorial differences visible immediately, showing which regions face stronger labor market pressure in the latest year.",

  "charts/r_regional_unemployment_trends.png":
    "Small multiples avoid visual clutter and make each region’s trajectory easier to read without forcing all lines into one crowded chart.",

  "charts/r_regional_unemployment_gap.png":
    "The regional gap shows how far apart the highest and lowest regional unemployment rates are each year.",

  "charts/r_regional_unemployment_heatmap.png":
    "The heatmap is useful for spotting persistent unemployment pressure across both time and place.",

  "charts/r_regional_unemployment_change.png":
    "The change chart shows which regions improved the most over the available period."
};

// =====================================================
// KPI data
// =====================================================

async function loadSiteData() {
  try {
    const response = await fetch("site_data.json");
    if (!response.ok) throw new Error("site_data.json not found");

    const data = await response.json();
    const kpis = data.kpis;

    animateTextNumber(
      getElement("kpi-high-region-value"),
      kpis.highest_latest_region.value
    );
    setText(
      "kpi-high-region-text",
      `${kpis.highest_latest_region.region} had the highest unemployment rate in ${data.latest_year}.`
    );

    animateTextNumber(
      getElement("kpi-low-region-value"),
      kpis.lowest_latest_region.value
    );
    setText(
      "kpi-low-region-text",
      `${kpis.lowest_latest_region.region} had the lowest unemployment rate in ${data.latest_year}.`
    );

    animateTextNumber(
      getElement("kpi-gap-value"),
      kpis.latest_regional_gap.value
    );
    setText(
      "kpi-gap-text",
      `Difference between the highest and lowest regional rate in ${kpis.latest_regional_gap.year}.`
    );

    animateTextNumber(
      getElement("kpi-improvement-value"),
      kpis.biggest_improvement.value
    );
    setText(
      "kpi-improvement-text",
      `${kpis.biggest_improvement.region} had the largest decrease between ${data.first_year} and ${data.latest_year}.`
    );
  } catch (error) {
    console.warn("Could not load site_data.json", error);
  }
}

loadSiteData();

// =====================================================
// Official data
// =====================================================

async function loadOfficialData() {
  try {
    const response = await fetch("official_data.json");
    if (!response.ok) throw new Error("official_data.json not found");

    const data = await response.json();
    const overview = data.overview;

    setText("official-summary-main", data.summary.main);
    setText("official-summary-gap", data.summary.latest_gap);
    setText("official-summary-change", data.summary.change);

    setText("official-coverage", `${overview.first_year}–${overview.latest_year}`);
    animateTextNumber(getElement("official-regions"), overview.regions_count);
    animateTextNumber(getElement("official-latest-gap"), overview.latest_gap);

    setText(
      "official-widest-gap",
      `${overview.widest_gap} in ${overview.widest_gap_year}`
    );

    renderOfficialRanking(
      "official-high-ranking-table",
      data.rankings.highest_latest,
      "rate"
    );

    renderOfficialRanking(
      "official-low-ranking-table",
      data.rankings.lowest_latest,
      "rate"
    );

    renderOfficialRanking(
      "official-improvement-table",
      data.rankings.biggest_improvements,
      "change",
      true
    );

    renderOfficialRanking(
      "official-persistent-table",
      data.rankings.persistent_high,
      "average",
      true
    );
  } catch (error) {
    console.warn("Could not load official_data.json", error);
  }
}

function renderOfficialRanking(containerId, rows, valueKey, showSubvalue = false) {
  const container = getElement(containerId);
  if (!container || !rows) return;

  container.innerHTML = rows
    .map((row, index) => {
      let subvalue = "";

      if (showSubvalue && row.first_rate && row.latest_rate) {
        subvalue = `<div class="official-subvalue">${row.first_rate} → ${row.latest_rate}</div>`;
      }

      if (showSubvalue && row.max && row.min) {
        subvalue = `<div class="official-subvalue">Range: ${row.min}–${row.max}</div>`;
      }

      return `
        <div class="official-row">
          <div class="official-rank">${index + 1}</div>
          <div>
            <div class="official-region">${row.region}</div>
            ${subvalue}
          </div>
          <div class="official-value">${row[valueKey]}</div>
        </div>
      `;
    })
    .join("");
}

loadOfficialData();

// =====================================================
// Scroll reveal
// =====================================================

const revealElements = document.querySelectorAll(".reveal");

const revealObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("visible");
        revealObserver.unobserve(entry.target);
      }
    });
  },
  {
    threshold: 0.14,
    rootMargin: "0px 0px -40px 0px",
  }
);

revealElements.forEach((element, index) => {
  element.style.transitionDelay = `${Math.min(index * 55, 360)}ms`;
  revealObserver.observe(element);
});

// =====================================================
// Header + progress bar
// =====================================================

const header = document.querySelector(".site-header");
const scrollProgress = getElement("scroll-progress");

function updateScrollState() {
  if (header) {
    header.classList.toggle("scrolled", window.scrollY > 20);
  }

  if (scrollProgress) {
    const scrollableHeight =
      document.documentElement.scrollHeight - window.innerHeight;

    const progress =
      scrollableHeight > 0 ? (window.scrollY / scrollableHeight) * 100 : 0;

    scrollProgress.style.width = `${progress}%`;
  }
}

window.addEventListener("scroll", updateScrollState);
updateScrollState();

// =====================================================
// Active nav
// =====================================================

const sections = document.querySelectorAll("section[id]");
const navLinks = document.querySelectorAll(".nav-links a");

const sectionObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      const id = entry.target.getAttribute("id");

      if (entry.isIntersecting) {
        navLinks.forEach((link) => {
          link.classList.toggle(
            "active",
            link.getAttribute("href") === `#${id}`
          );
        });
      }
    });
  },
  {
    threshold: 0.35,
  }
);

sections.forEach((section) => sectionObserver.observe(section));

// =====================================================
// Chart switching
// =====================================================

const chartTabs = document.querySelectorAll(".chart-tab");
const mainChart = getElement("main-chart");
const chartTitle = getElement("chart-title");
const chartDescription = getElement("chart-description");
const analystNote = getElement("analyst-note");

function updateAnalystNote(chartPath) {
  if (!analystNote) return;

  const note = chartNotes[chartPath];
  if (!note) return;

  analystNote.innerHTML = `
    <span>Analyst note</span>
    <p>${note}</p>
  `;
}

function switchChart(tab) {
  const nextChart = tab.dataset.chart;
  const nextTitle = tab.dataset.title;
  const nextDescription = tab.dataset.description;

  if (!nextChart || !mainChart) return;

  chartTabs.forEach((button) => {
    button.classList.remove("active");
    button.setAttribute("aria-selected", "false");
    button.setAttribute("tabindex", "-1");
  });

  tab.classList.add("active");
  tab.setAttribute("aria-selected", "true");
  tab.setAttribute("tabindex", "0");

  mainChart.classList.add("switching");

  setTimeout(() => {
    mainChart.src = nextChart;
    mainChart.alt = nextTitle || "Selected chart";

    if (chartTitle) chartTitle.textContent = nextTitle;
    if (chartDescription) chartDescription.textContent = nextDescription;

    updateAnalystNote(nextChart);

    mainChart.onload = () => {
      mainChart.classList.remove("switching");
    };
  }, 180);
}

chartTabs.forEach((tab, index) => {
  tab.setAttribute("role", "tab");
  tab.setAttribute("tabindex", tab.classList.contains("active") ? "0" : "-1");
  tab.setAttribute(
    "aria-selected",
    tab.classList.contains("active") ? "true" : "false"
  );

  tab.addEventListener("click", () => switchChart(tab));

  tab.addEventListener("keydown", (event) => {
    const right = event.key === "ArrowRight" || event.key === "ArrowDown";
    const left = event.key === "ArrowLeft" || event.key === "ArrowUp";

    if (!right && !left) return;

    event.preventDefault();

    const nextIndex = right
      ? (index + 1) % chartTabs.length
      : (index - 1 + chartTabs.length) % chartTabs.length;

    chartTabs[nextIndex].focus();
    chartTabs[nextIndex].click();
  });
});

// =====================================================
// Chart modal
// =====================================================

const chartModal = getElement("chart-modal");
const modalChart = getElement("modal-chart");
const modalClose = getElement("modal-close");
const modalTrigger = getElement("chart-modal-trigger");

function openModal() {
  if (!chartModal || !modalChart || !mainChart) return;

  modalChart.src = mainChart.src;
  modalChart.alt = mainChart.alt;

  chartModal.classList.add("open");
  chartModal.setAttribute("aria-hidden", "false");
  document.body.style.overflow = "hidden";
}

function closeModal() {
  if (!chartModal) return;

  chartModal.classList.remove("open");
  chartModal.setAttribute("aria-hidden", "true");
  document.body.style.overflow = "";
}

if (modalTrigger) modalTrigger.addEventListener("click", openModal);
if (modalClose) modalClose.addEventListener("click", closeModal);

if (chartModal) {
  chartModal.addEventListener("click", (event) => {
    if (
      event.target.classList.contains("modal") ||
      event.target.classList.contains("modal-backdrop")
    ) {
      closeModal();
    }
  });
}

window.addEventListener("keydown", (event) => {
  if (event.key === "Escape") closeModal();
});

// =====================================================
// Region Lens
// =====================================================

let regionProfiles = [];

async function loadRegionProfiles() {
  try {
    const response = await fetch("region_profiles.json");
    if (!response.ok) throw new Error("region_profiles.json not found");

    regionProfiles = await response.json();
    populateRegionSelector();

    const highestLatest =
      [...regionProfiles].sort((a, b) => b.latest_rate - a.latest_rate)[0];

    if (highestLatest) {
      const select = getElement("region-select");
      if (select) select.value = highestLatest.geo_code;
      renderRegionProfile(highestLatest.geo_code);
    }
  } catch (error) {
    console.warn("Could not load region_profiles.json", error);
  }
}

function populateRegionSelector() {
  const select = getElement("region-select");
  if (!select || regionProfiles.length === 0) return;

  select.innerHTML = regionProfiles
    .map(
      (profile) =>
        `<option value="${profile.geo_code}">${profile.geo_label}</option>`
    )
    .join("");

  select.addEventListener("change", () => {
    renderRegionProfile(select.value);
  });
}

function buildRegionSummary(profile) {
  const change = Number(profile.change_pp);
  const changeText =
    change < 0
      ? `decreased by ${Math.abs(change).toFixed(1)} percentage points`
      : change > 0
        ? `increased by ${change.toFixed(1)} percentage points`
        : "remained broadly unchanged";

  let rankText = "sits near the middle of the regional distribution";

  if (profile.rank_latest <= 3) {
    rankText = "is among the regions with the highest latest unemployment";
  } else if (profile.rank_latest >= profile.latest_total_regions - 2) {
    rankText = "is among the regions with the lowest latest unemployment";
  }

  return `${profile.geo_label} ${rankText}. Its unemployment rate ${changeText} between ${profile.first_year} and ${profile.latest_year}.`;
}

function renderRegionProfile(regionCode) {
  const profile = regionProfiles.find((item) => item.geo_code === regionCode);
  if (!profile) return;

  setText("lens-region-name", profile.geo_label);
  setText("lens-summary", buildRegionSummary(profile));

  animateTextNumber(getElement("lens-latest-rate"), formatPercent(profile.latest_rate));
  animateTextNumber(getElement("lens-change"), formatSignedPp(profile.change_pp));
  animateTextNumber(getElement("lens-average"), formatPercent(profile.average_rate));

  setText(
    "lens-rank",
    `${profile.rank_latest} / ${profile.latest_total_regions}`
  );

  setText("sparkline-range", `${profile.first_year}–${profile.latest_year}`);

  renderSparkline(profile.trend);
}

function renderSparkline(trend) {
  const line = getElement("sparkline-line");
  const area = getElement("sparkline-area");
  const pointsLayer = getElement("sparkline-points");

  if (!line || !area || !pointsLayer || !trend || trend.length === 0) return;

  const width = 520;
  const height = 220;
  const paddingX = 24;
  const paddingY = 28;

  const rates = trend.map((point) => Number(point.rate));
  const minRate = Math.min(...rates);
  const maxRate = Math.max(...rates);
  const range = maxRate - minRate || 1;

  const coordinates = trend.map((point, index) => {
    const x =
      paddingX + (index / (trend.length - 1)) * (width - paddingX * 2);

    const y =
      height -
      paddingY -
      ((Number(point.rate) - minRate) / range) * (height - paddingY * 2);

    return {
      x,
      y,
      year: point.year,
      rate: point.rate,
    };
  });

  const pointString = coordinates
    .map((point) => `${point.x.toFixed(1)},${point.y.toFixed(1)}`)
    .join(" ");

  const first = coordinates[0];
  const last = coordinates[coordinates.length - 1];

  const areaPath = `
    M ${first.x.toFixed(1)} ${height - paddingY}
    L ${pointString}
    L ${last.x.toFixed(1)} ${height - paddingY}
    Z
  `;

  line.setAttribute("points", pointString);
  area.setAttribute("d", areaPath);

  pointsLayer.innerHTML = coordinates
    .map((point, index) => {
      const isLatest = index === coordinates.length - 1;
      return `
        <circle
          class="sparkline-point ${isLatest ? "latest" : ""}"
          cx="${point.x.toFixed(1)}"
          cy="${point.y.toFixed(1)}"
          r="${isLatest ? 5.5 : 4}"
        />
      `;
    })
    .join("");

  setText("sparkline-start", `${first.year}: ${Number(first.rate).toFixed(1)}%`);
  setText("sparkline-end", `${last.year}: ${Number(last.rate).toFixed(1)}%`);
}

loadRegionProfiles();

// =====================================================
// Timeline
// =====================================================

let timelineData = [];

async function loadTimelineData() {
  try {
    const response = await fetch("timeline_data.json");
    if (!response.ok) throw new Error("timeline_data.json not found");

    timelineData = await response.json();

    const slider = getElement("year-slider");
    if (!slider || timelineData.length === 0) return;

    slider.min = 0;
    slider.max = timelineData.length - 1;
    slider.value = timelineData.length - 1;

    renderTimelineYear(Number(slider.value), false);

    slider.addEventListener("input", () => {
      renderTimelineYear(Number(slider.value), true);
    });
  } catch (error) {
    console.warn("Could not load timeline_data.json", error);
  }
}

function renderTimelineYear(index, animate = true) {
  const item = timelineData[index];

  if (!item) return;

  if (animate) {
    document.querySelectorAll(".timeline-card").forEach((card) => {
      card.classList.add("is-updating");
    });
  }

  setText("timeline-year", item.year);

  animateTextNumber(
    getElement("timeline-high-rate"),
    `${item.highest_rate.toFixed(1)}%`
  );
  setText("timeline-high-region", item.highest_region);

  animateTextNumber(
    getElement("timeline-low-rate"),
    `${item.lowest_rate.toFixed(1)}%`
  );
  setText("timeline-low-region", item.lowest_region);

  animateTextNumber(
    getElement("timeline-gap"),
    `${item.regional_gap.toFixed(1)} pp`
  );

  animateTextNumber(
    getElement("timeline-average"),
    `${item.average_rate.toFixed(1)}%`
  );

  setText("timeline-interpretation", item.interpretation);

  if (animate) {
    setTimeout(() => {
      document.querySelectorAll(".timeline-card").forEach((card) => {
        card.classList.remove("is-updating");
      });
    }, 140);
  }
}

loadTimelineData();

// =====================================================
// Loaded state
// =====================================================

window.addEventListener("load", () => {
  document.body.classList.add("loaded");
});