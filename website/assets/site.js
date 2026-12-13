document.documentElement.classList.add("js");

const isChineseDoc = document.documentElement.lang?.toLowerCase().startsWith("zh");
const reducedMotionMq = window.matchMedia("(prefers-reduced-motion: reduce)");
const mobileNavMq = window.matchMedia("(max-width: 860px)");
const wideTocMq = window.matchMedia("(min-width: 1200px)");

function prefersReducedMotion() {
  return reducedMotionMq.matches;
}

/* --- 1. Header height sync, scroll sentinel & reading progress fallback --- */
const siteHeader = document.querySelector(".site-header");
const navToggle = document.querySelector(".nav-toggle");
const primaryNav = document.querySelector(".primary-nav");
const primaryNavList = document.querySelector(".primary-nav-list");
const scrollProgress = document.querySelector(".scroll-progress");

function syncHeaderHeight() {
  if (!siteHeader || primaryNav?.classList.contains("is-open")) return;
  document.documentElement.style.setProperty(
    "--header-h",
    `${Math.round(siteHeader.getBoundingClientRect().height)}px`
  );
}

syncHeaderHeight();

if (siteHeader && "ResizeObserver" in window) {
  new ResizeObserver(syncHeaderHeight).observe(siteHeader);
}

if (siteHeader && "IntersectionObserver" in window) {
  const scrollSentinel = document.createElement("div");
  scrollSentinel.className = "scroll-sentinel";
  scrollSentinel.setAttribute("aria-hidden", "true");
  document.body.prepend(scrollSentinel);

  new IntersectionObserver(
    ([entry]) => {
      siteHeader.classList.toggle("is-scrolled", !entry.isIntersecting);
    },
    { threshold: 0 }
  ).observe(scrollSentinel);
}

if (
  scrollProgress &&
  (!window.CSS?.supports || !window.CSS.supports("animation-timeline", "scroll()"))
) {
  let progressTicking = false;
  const updateProgress = () => {
    progressTicking = false;
    const scrollable =
      document.documentElement.scrollHeight - window.innerHeight;
    const ratio =
      scrollable > 0 ? Math.min(1, Math.max(0, window.scrollY / scrollable)) : 0;
    scrollProgress.style.setProperty("--scroll-progress", ratio.toFixed(4));
  };

  updateProgress();
  window.addEventListener(
    "scroll",
    () => {
      if (!progressTicking) {
        progressTicking = true;
        requestAnimationFrame(updateProgress);
      }
    },
    { passive: true }
  );
  window.addEventListener("resize", updateProgress, { passive: true });
}

/* --- 2. Mobile drawer navigation (Grid 0fr->1fr + inert isolation) --- */
function syncNavInert() {
  if (!primaryNav) return;
  if (mobileNavMq.matches) {
    primaryNav.inert = !primaryNav.classList.contains("is-open");
  } else {
    primaryNav.inert = false;
  }
}

function setNavigationOpen(isOpen) {
  if (!navToggle || !primaryNav) return;
  navToggle.setAttribute("aria-expanded", String(isOpen));
  primaryNav.classList.toggle("is-open", isOpen);
  syncNavInert();
  if (!isOpen) {
    requestAnimationFrame(syncHeaderHeight);
  }
}

syncNavInert();

navToggle?.addEventListener("click", () => {
  setNavigationOpen(navToggle.getAttribute("aria-expanded") !== "true");
});

primaryNav?.addEventListener("click", (event) => {
  if (event.target.closest("a")) setNavigationOpen(false);
});

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && primaryNav?.classList.contains("is-open")) {
    setNavigationOpen(false);
    navToggle?.focus();
  }
});

document.addEventListener("pointerdown", (event) => {
  if (
    primaryNav?.classList.contains("is-open") &&
    !event.target.closest(".site-header")
  ) {
    setNavigationOpen(false);
  }
});

mobileNavMq.addEventListener("change", (event) => {
  if (!event.matches && primaryNav?.classList.contains("is-open")) {
    setNavigationOpen(false);
  } else {
    syncNavInert();
    syncHeaderHeight();
  }
});

/* --- 3. Desktop magnetic hover pill on primary navigation --- */
if (primaryNavList) {
  const navLinks = [...primaryNavList.querySelectorAll("a")];
  const currentNavLink =
    primaryNavList.querySelector('a[aria-current="page"]') || null;

  let hoverPill = primaryNavList.querySelector(".nav-hover-pill");
  if (!hoverPill) {
    hoverPill = document.createElement("span");
    hoverPill.className = "nav-hover-pill";
    hoverPill.setAttribute("aria-hidden", "true");
    primaryNavList.prepend(hoverPill);
  }

  let activePillTarget = currentNavLink;

  function syncNavPill(target = activePillTarget, isHover = false) {
    if (mobileNavMq.matches || !target) {
      primaryNavList.classList.remove("has-pill", "is-hovering");
      return;
    }
    primaryNavList.style.setProperty("--nav-x", `${target.offsetLeft}px`);
    primaryNavList.style.setProperty("--nav-w", `${target.offsetWidth}px`);
    primaryNavList.classList.add("has-pill");
    primaryNavList.classList.toggle("is-hovering", isHover);
  }

  syncNavPill(currentNavLink, false);
  requestAnimationFrame(() => {
    syncNavPill(currentNavLink, false);
    primaryNavList.classList.add("is-ready");
  });

  navLinks.forEach((link) => {
    link.addEventListener("pointerenter", () => {
      activePillTarget = link;
      syncNavPill(link, true);
    });
    link.addEventListener("focus", () => {
      activePillTarget = link;
      syncNavPill(link, true);
    });
  });

  primaryNavList.addEventListener("pointerleave", () => {
    activePillTarget = currentNavLink;
    syncNavPill(currentNavLink, false);
  });

  primaryNavList.addEventListener("focusout", (event) => {
    if (!primaryNavList.contains(event.relatedTarget)) {
      activePillTarget = currentNavLink;
      syncNavPill(currentNavLink, false);
    }
  });

  if ("ResizeObserver" in window) {
    const navRo = new ResizeObserver(() =>
      syncNavPill(
        activePillTarget,
        activePillTarget !== currentNavLink && Boolean(activePillTarget)
      )
    );
    navRo.observe(primaryNavList);
  }

  document.fonts?.ready?.then(() => syncNavPill(activePillTarget, false));
}

/* --- 4. Artifact Explorer shared sliding indicator & panels --- */
document.querySelectorAll('[role="tablist"]').forEach((tabList) => {
  const tabs = [...tabList.querySelectorAll("[data-artifact-tab]")];
  if (!tabs.length) return;

  let indicator = tabList.querySelector(".tab-indicator");
  if (!indicator) {
    indicator = document.createElement("span");
    indicator.className = "tab-indicator";
    indicator.setAttribute("aria-hidden", "true");
    tabList.prepend(indicator);
  }

  let activeTab =
    tabs.find((tab) => tab.getAttribute("aria-selected") === "true") || tabs[0];

  function syncIndicator(targetTab = activeTab) {
    if (!targetTab) return;
    tabList.style.setProperty("--ind-x", `${targetTab.offsetLeft}px`);
    tabList.style.setProperty("--ind-w", `${targetTab.offsetWidth}px`);
  }

  function activateTab(nextTab, { moveFocus = false, scrollTab = false } = {}) {
    activeTab = nextTab;
    tabs.forEach((tab) => {
      const isActive = tab === nextTab;
      const panel = document.getElementById(tab.dataset.artifactTab);
      tab.classList.toggle("is-active", isActive);
      tab.setAttribute("aria-selected", String(isActive));
      tab.tabIndex = isActive ? 0 : -1;
      if (panel) {
        panel.classList.toggle("is-active", isActive);
        panel.hidden = isActive ? false : "until-found";
        if (isActive) {
          panel.setAttribute("tabindex", "0");
        } else {
          panel.removeAttribute("tabindex");
        }
      }
    });

    syncIndicator(nextTab);

    if (scrollTab) {
      const targetLeft =
        nextTab.offsetLeft - (tabList.clientWidth - nextTab.offsetWidth) / 2;
      tabList.scrollTo({
        left: Math.max(0, targetLeft),
        behavior: prefersReducedMotion() ? "auto" : "smooth",
      });
    }
    if (moveFocus) {
      nextTab.focus();
    }
  }

  activateTab(activeTab);

  requestAnimationFrame(() => {
    syncIndicator(activeTab);
    tabList.classList.add("is-ready");
  });

  if ("ResizeObserver" in window) {
    const ro = new ResizeObserver(() => syncIndicator(activeTab));
    ro.observe(tabList);
    tabs.forEach((tab) => ro.observe(tab));
  }

  document.fonts?.ready?.then(() => syncIndicator(activeTab));

  tabs.forEach((tab, index) => {
    const panel = document.getElementById(tab.dataset.artifactTab);
    panel?.addEventListener("beforematch", () => {
      activateTab(tab, { scrollTab: true });
    });

    tab.addEventListener("click", () => {
      activateTab(tab, { scrollTab: true });
    });

    tab.addEventListener("keydown", (event) => {
      let nextIndex;
      if (event.key === "ArrowRight" || event.key === "ArrowDown") {
        nextIndex = (index + 1) % tabs.length;
      } else if (event.key === "ArrowLeft" || event.key === "ArrowUp") {
        nextIndex = (index - 1 + tabs.length) % tabs.length;
      } else if (event.key === "Home") {
        nextIndex = 0;
      } else if (event.key === "End") {
        nextIndex = tabs.length - 1;
      } else {
        return;
      }
      event.preventDefault();
      activateTab(tabs[nextIndex], { moveFocus: true, scrollTab: true });
    });
  });
});

/* --- 5. Responsive On-Page Sticky TOC + Rail Scrollspy with Click-Lock --- */
const docTocWrap = document.querySelector(".doc-toc-wrap");
const docToc = document.querySelector(".doc-toc");
const docTocList = document.querySelector(".doc-toc-list");

if (docToc && docTocList) {
  const tocLinks = [...docTocList.querySelectorAll('a[href^="#"]')];
  const tocItems = tocLinks
    .map((link) => {
      const id = link.getAttribute("href").slice(1);
      const el = document.getElementById(id);
      return el ? { id, link, el } : null;
    })
    .filter(Boolean);

  if (tocItems.length) {
    let activeTocId = tocItems[0].id;
    let lockedTocId = null;
    let lockTimer = 0;

    function syncTocBarHeight() {
      if (!docTocWrap) return;
      if (wideTocMq.matches) {
        document.documentElement.style.setProperty("--toc-bar-h", "0px");
      } else {
        document.documentElement.style.setProperty(
          "--toc-bar-h",
          `${Math.round(docTocWrap.getBoundingClientRect().height)}px`
        );
      }
    }

    function updateTocOverflowHints() {
      if (wideTocMq.matches) {
        docToc.classList.remove("has-overflow-left", "has-overflow-right");
        return;
      }
      const maxScroll = docTocList.scrollWidth - docTocList.clientWidth;
      docToc.classList.toggle("has-overflow-left", docTocList.scrollLeft > 4);
      docToc.classList.toggle(
        "has-overflow-right",
        maxScroll - docTocList.scrollLeft > 4
      );
    }

    function syncTocThumb(targetItem, { scrollChip = false } = {}) {
      if (!targetItem) return;
      if (wideTocMq.matches) {
        docTocList.style.setProperty(
          "--toc-y",
          `${targetItem.link.offsetTop}px`
        );
        docTocList.style.setProperty(
          "--toc-h",
          `${targetItem.link.offsetHeight}px`
        );
      } else if (scrollChip) {
        const targetLeft =
          targetItem.link.offsetLeft -
          (docTocList.clientWidth - targetItem.link.offsetWidth) / 2;
        docTocList.scrollTo({
          left: Math.max(0, targetLeft),
          behavior: prefersReducedMotion() ? "auto" : "smooth",
        });
      }
    }

    function setActiveToc(nextId, { scrollChip = false, force = false } = {}) {
      if (!force && nextId === activeTocId) return;
      const matched = tocItems.find((item) => item.id === nextId);
      if (!matched) return;
      activeTocId = nextId;

      tocItems.forEach((item) => {
        const isCurrent = item.id === nextId;
        item.link.classList.toggle("is-active", isCurrent);
        if (isCurrent) {
          item.link.setAttribute("aria-current", "location");
        } else {
          item.link.removeAttribute("aria-current");
        }
      });

      syncTocThumb(matched, { scrollChip });
    }

    function evaluateScrollspy() {
      if (lockedTocId) return;

      const nearBottom =
        window.innerHeight + window.scrollY >=
        document.documentElement.scrollHeight - 28;
      if (nearBottom) {
        setActiveToc(tocItems[tocItems.length - 1].id, { scrollChip: true });
        return;
      }

      const triggerLine = Math.max(130, window.innerHeight * 0.26);
      let candidate = tocItems[0].id;
      for (const item of tocItems) {
        if (item.el.getBoundingClientRect().top <= triggerLine) {
          candidate = item.id;
        } else {
          break;
        }
      }
      setActiveToc(candidate, { scrollChip: true });
    }

    function unlockScrollspy() {
      if (!lockedTocId) return;
      lockedTocId = null;
      window.clearTimeout(lockTimer);
      window.removeEventListener("scrollend", unlockScrollspy);
    }

    tocItems.forEach((item) => {
      item.link.addEventListener("click", () => {
        lockedTocId = item.id;
        setActiveToc(item.id, { scrollChip: true, force: true });
        window.clearTimeout(lockTimer);
        window.removeEventListener("scrollend", unlockScrollspy);
        window.addEventListener("scrollend", unlockScrollspy, { once: true });
        lockTimer = window.setTimeout(unlockScrollspy, 650);
      });
    });

    const initialHash = window.location.hash.slice(1);
    const initialItem =
      tocItems.find((item) => item.id === initialHash) || tocItems[0];
    setActiveToc(initialItem.id, { scrollChip: false, force: true });
    syncTocBarHeight();
    updateTocOverflowHints();

    requestAnimationFrame(() => {
      evaluateScrollspy();
      const current = tocItems.find((item) => item.id === activeTocId);
      syncTocThumb(current, { scrollChip: false });
      docTocList.classList.add("is-ready");
      updateTocOverflowHints();
    });

    if ("IntersectionObserver" in window) {
      const sectionObserver = new IntersectionObserver(
        () => evaluateScrollspy(),
        { rootMargin: "-18% 0px -65% 0px", threshold: [0, 0.2, 0.6, 1] }
      );
      const allDocSections = document.querySelectorAll(".doc-content > .section");
      (allDocSections.length
        ? [...allDocSections]
        : tocItems.map((i) => i.el)
      ).forEach((sec) => sectionObserver.observe(sec));
    }

    let spyTicking = false;
    window.addEventListener(
      "scroll",
      () => {
        if (lockedTocId || spyTicking) return;
        spyTicking = true;
        requestAnimationFrame(() => {
          spyTicking = false;
          evaluateScrollspy();
        });
      },
      { passive: true }
    );

    docTocList.addEventListener("scroll", updateTocOverflowHints, {
      passive: true,
    });

    wideTocMq.addEventListener("change", () => {
      syncTocBarHeight();
      const current = tocItems.find((item) => item.id === activeTocId);
      syncTocThumb(current, { scrollChip: true });
      updateTocOverflowHints();
    });

    if ("ResizeObserver" in window) {
      const tocRo = new ResizeObserver(() => {
        syncTocBarHeight();
        const current = tocItems.find((item) => item.id === activeTocId);
        syncTocThumb(current, { scrollChip: false });
        updateTocOverflowHints();
      });
      tocRo.observe(docTocList);
      if (docTocWrap) tocRo.observe(docTocWrap);
    }

    document.fonts?.ready?.then(() => {
      const current = tocItems.find((item) => item.id === activeTocId);
      syncTocThumb(current, { scrollChip: false });
      updateTocOverflowHints();
    });
  }
}

/* --- 6. Homepage 60-Second Micro-Progress & Floating Back-to-Top --- */
const snapshotProgress = document.querySelector(".snapshot-progress");
if (snapshotProgress) {
  const stepLinks = [
    ...snapshotProgress.querySelectorAll('a[href^="#snapshot-"]'),
  ];
  const stepItems = stepLinks
    .map((link) => {
      const el = document.getElementById(link.getAttribute("href").slice(1));
      return el ? { link, el } : null;
    })
    .filter(Boolean);

  if (stepItems.length) {
    const syncSnapshotSteps = () => {
      const trigger = window.innerHeight * 0.42;
      let activeIdx = 0;
      stepItems.forEach((item, idx) => {
        if (item.el.getBoundingClientRect().top <= trigger) {
          activeIdx = idx;
        }
      });
      stepItems.forEach((item, idx) => {
        item.link.classList.toggle("is-active", idx === activeIdx);
      });
    };

    syncSnapshotSteps();
    let stepTicking = false;
    window.addEventListener(
      "scroll",
      () => {
        if (!stepTicking) {
          stepTicking = true;
          requestAnimationFrame(() => {
            stepTicking = false;
            syncSnapshotSteps();
          });
        }
      },
      { passive: true }
    );
  }
}

if ("IntersectionObserver" in window) {
  const topThreshold = document.createElement("div");
  topThreshold.className = "top-threshold-sentinel";
  topThreshold.setAttribute("aria-hidden", "true");
  document.body.prepend(topThreshold);

  const backToTop = document.createElement("button");
  backToTop.type = "button";
  backToTop.className = "back-to-top";
  backToTop.setAttribute(
    "aria-label",
    isChineseDoc ? "返回页面顶部" : "Back to top"
  );
  backToTop.textContent = isChineseDoc ? "↑ 顶部" : "↑ Top";
  document.body.append(backToTop);

  backToTop.addEventListener("click", () => {
    window.scrollTo({
      top: 0,
      behavior: prefersReducedMotion() ? "auto" : "smooth",
    });
  });

  new IntersectionObserver(
    ([entry]) => {
      const pageIsLong =
        document.documentElement.scrollHeight > window.innerHeight * 2;
      backToTop.classList.toggle(
        "is-visible",
        pageIsLong && !entry.isIntersecting
      );
    },
    { threshold: 0 }
  ).observe(topThreshold);
}

/* --- 7. Chart viewport progressive grow --- */
const charts = document.querySelectorAll(
  ".model-chart-card, .ablation-chart, .ci-chart"
);
if (charts.length) {
  charts.forEach((chart) => {
    chart
      .querySelectorAll(".rank-chart-row, .ablation-row, .ci-row")
      .forEach((row, idx) => {
        row.style.setProperty("--row-index", String(idx));
      });
  });

  if ("IntersectionObserver" in window && !prefersReducedMotion()) {
    const chartObserver = new IntersectionObserver(
      (entries, observer) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-inview");
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.18 }
    );

    charts.forEach((chart) => {
      chart.classList.add("chart-observed");
      chartObserver.observe(chart);
    });
  }
}

/* --- 8. Copy button handler --- */
document.addEventListener("click", async (event) => {
  const button = event.target.closest("[data-copy-target]");
  if (!button) return;

  const targetId = button.getAttribute("data-copy-target");
  const target = document.getElementById(targetId);
  if (!target) return;

  const originalLabel =
    button.dataset.originalLabel || button.textContent.trim();
  button.dataset.originalLabel = originalLabel;
  const isChinese = originalLabel.includes("复制") || isChineseDoc;
  const text = target.textContent.trim();

  try {
    await navigator.clipboard.writeText(text);
    button.textContent = isChinese ? "已复制" : "Copied";
    button.classList.add("is-copied");
  } catch {
    button.textContent = isChinese ? "复制失败" : "Copy failed";
  }

  window.clearTimeout(button._copyTimer);
  button._copyTimer = window.setTimeout(() => {
    button.textContent = originalLabel;
    button.classList.remove("is-copied");
  }, 1800);
});
