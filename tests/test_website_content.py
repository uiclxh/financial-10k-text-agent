from __future__ import annotations

from pathlib import Path
from zipfile import ZipFile

WEBSITE_DIR = Path("website")
WORKING_PAPER = Path("docs/working_paper/auditing_predictive_information_in_sec_10k_text.pdf")
WORKING_PAPER_SSRN_URL = "https://ssrn.com/abstract=6974978"

OBSOLETE_VALUES = {
    "4,716",
    "0.2606",
    "0.3133",
    "568",
    "50_company_public_fmp_alpha_2016_2025_v1",
}

REQUIRED_VALUES = {
    "50_company_public_fmp_alpha_2016_2025_v4",
    "8,133",
    "0.2395",
    "0.3668",
    "594",
}


def test_website_contains_no_obsolete_release_values() -> None:
    for page in WEBSITE_DIR.glob("*.html"):
        text = page.read_text(encoding="utf-8")
        for value in OBSOLETE_VALUES:
            assert value not in text, f"{page}: obsolete value {value}"


def test_website_contains_current_v4_values() -> None:
    combined = "\n".join(page.read_text(encoding="utf-8") for page in WEBSITE_DIR.glob("*.html"))
    for value in REQUIRED_VALUES:
        assert value in combined, f"missing current v4 value {value}"


def test_chinese_pages_are_utf8_and_translated() -> None:
    for page in WEBSITE_DIR.glob("*.zh-CN.html"):
        text = page.read_text(encoding="utf-8")
        assert "Financial 10-K Text Agent" in text
        assert any(term in text for term in ("预注册", "样本外", "方法与审计"))
        assert "鐢" not in text
        assert "涓" not in text


def test_homepages_link_public_working_paper_and_contribution_evidence() -> None:
    assert WORKING_PAPER.is_file()
    assert WORKING_PAPER.stat().st_size > 100_000
    for page in (WEBSITE_DIR / "index.html", WEBSITE_DIR / "index.zh-CN.html"):
        text = page.read_text(encoding="utf-8")
        assert WORKING_PAPER_SSRN_URL in text
        assert "Read Working Paper" in text or "阅读 Working Paper" in text
        assert "50_company_public_fmp_alpha_v4.yaml" in text
        assert "specification_registry.json" in text
        assert "/tree/main/src/text_factor_lab" in text
        assert "/tree/main/tests" in text


def test_homepages_explain_project_in_60_seconds() -> None:
    english = (WEBSITE_DIR / "index.html").read_text(encoding="utf-8")
    chinese = (WEBSITE_DIR / "index.zh-CN.html").read_text(encoding="utf-8")

    assert 'id="sixty-seconds"' in english
    assert "The Project in 60 Seconds" in english
    assert "Research question" in english
    assert "What I built" in english
    assert "What is not established" in english
    assert "Evidence boundary" in english
    assert "1 prediction + 1 portfolio test" in english
    assert "0 critical failures" in english
    assert "2 scope warnings" in english
    assert "0 / 2" not in english

    assert 'id="sixty-seconds"' in chinese
    assert "60 秒读懂这个项目" in chinese
    assert "研究问题" in chinese
    assert "我完成的工作" in chinese
    assert "没有证明什么" in chinese
    assert "证据边界" in chinese
    assert "1 个主预测 + 1 个主组合检验" in chinese
    assert "0 个关键失败" in chinese
    assert "2 个范围警告" in chinese
    assert "0 / 2" not in chinese


def test_result_pages_explain_metric_and_uncertainty() -> None:
    english = (WEBSITE_DIR / "results.html").read_text(encoding="utf-8")
    chinese = (WEBSITE_DIR / "results.zh-CN.html").read_text(encoding="utf-8")

    assert "What Rank IC Does — and Does Not — Mean" in english
    assert "Agreement between two rankings" in english
    assert "Forecast precision, causal effects, or trading profit" in english
    assert "95% confidence interval" in english
    assert "only four OOS split clusters" in english
    assert "0 / 2" not in english

    assert "Rank IC 表示什么，又不表示什么" in chinese
    assert "两个排序之间的一致程度" in chinese
    assert "预测精度、因果效应或交易利润" in chinese
    assert "95% 置信区间" in chinese
    assert "只有四个样本外簇" in chinese
    assert "0 / 2" not in chinese


def test_result_pages_trace_a_real_filing_record() -> None:
    english = (WEBSITE_DIR / "results.html").read_text(encoding="utf-8")
    chinese = (WEBSITE_DIR / "results.zh-CN.html").read_text(encoding="utf-8")

    for text in (english, chinese):
        assert 'id="filing-trace"' in text
        assert "sec:0000789019:0001564590-22-026876:msft-10k_20220630.htm" in text
        assert "ITEM 1A. RISK FACTORS" in text
        assert "10,344" in text
        assert "459 · 4.44%" in text
        assert "332 · 3.21%" in text
        assert "2022-07-29" in text
        assert "2022-08-25" in text
        assert "d8c69513cd820ecdfa3b22decf2672591ced88996188c218d3ffa1439b6b528f" in text
        assert "b9fd4b02912605455cb3af934ee6b68001a8abfc44bf999310069f5788b436c3" in text

    assert "Trace a 10-K Through the Pipeline" in english
    assert "Excerpt shortened for display" in english
    assert "追踪一份 10-K 如何通过数据管线" in chinese
    assert "原文节选已缩短" in chinese


def test_result_pages_have_accessible_artifact_explorer() -> None:
    for page in (WEBSITE_DIR / "results.html", WEBSITE_DIR / "results.zh-CN.html"):
        text = page.read_text(encoding="utf-8")
        assert 'id="artifact-explorer"' in text
        assert 'role="tablist"' in text
        assert text.count('role="tab"') == 4
        assert text.count('role="tabpanel"') == 4
        assert "0.01502" in text
        assert "0.01377" in text
        assert "alpha=10.0" in text
        assert "208" in text
        assert "45" in text
        assert "50" in text
        assert "4d94dcf59e8f09ccd5b23e2902ec342e8c029126" in text
        assert "audit_report.json" in text

    script = (WEBSITE_DIR / "assets" / "site.js").read_text(encoding="utf-8")
    assert 'querySelectorAll(\'[role="tablist"]\')' in script
    assert 'tab.setAttribute("aria-selected"' in script
    assert 'event.key === "ArrowRight"' in script
    assert 'event.key === "Home"' in script


def test_application_kit_is_complete_and_evidence_bound() -> None:
    english = (WEBSITE_DIR / "application.html").read_text(encoding="utf-8")
    chinese = (WEBSITE_DIR / "application.zh-CN.html").read_text(encoding="utf-8")

    assert "Turn the Project Into Defensible Application Evidence" in english
    assert "One Project, Three Defensible Angles" in english
    assert "CV · compact version" in english
    assert "SOP · quantitative finance / MFE" in english
    assert "Interview · approximately 60 seconds" in english
    assert "Do not write “peer-reviewed publication.”" in english
    assert "tradable alpha was not established" in english

    assert "把项目转化为可信、可追问的申请证据" in chinese
    assert "同一项目，三种合规叙事角度" in chinese
    assert "申请英文表述" in chinese
    assert "不要写 “peer-reviewed publication”" in chinese
    assert "没有建立可交易 alpha" in chinese

    for text in (english, chinese):
        assert text.count('role="tab"') == 4
        assert text.count('role="tabpanel"') == 4
        assert "financial-10k-text-agent-application-brief.pdf" in text
        assert "financial-10k-text-agent-application-kit.zip" in text
        assert "docs/application_materials" in text


def test_application_downloads_and_editable_sources_exist() -> None:
    brief_pdf = WEBSITE_DIR / "assets" / "financial-10k-text-agent-application-brief.pdf"
    kit_zip = WEBSITE_DIR / "assets" / "financial-10k-text-agent-application-kit.zip"
    docs_dir = Path("docs/application_materials")

    assert brief_pdf.is_file()
    pdf_bytes = brief_pdf.read_bytes()
    assert pdf_bytes.startswith(b"%PDF-")
    assert len(pdf_bytes) > 30_000
    assert pdf_bytes.count(b"/Type /Page") >= 2

    expected_docs = {
        "README.md",
        "application_project_brief.md",
        "application_copy_blocks.md",
        "evidence_index.md",
        "financial-10k-text-agent-application-brief.pdf",
    }
    assert expected_docs <= {path.name for path in docs_dir.iterdir()}

    assert kit_zip.is_file()
    with ZipFile(kit_zip) as archive:
        assert expected_docs == set(archive.namelist())


def test_every_page_links_the_application_kit() -> None:
    for page in WEBSITE_DIR.glob("*.html"):
        text = page.read_text(encoding="utf-8")
        if page.name.endswith(".zh-CN.html"):
            assert 'href="application.zh-CN.html"' in text
        else:
            assert 'href="application.html"' in text


def test_every_page_has_accessible_mobile_navigation() -> None:
    for page in WEBSITE_DIR.glob("*.html"):
        text = page.read_text(encoding="utf-8")
        assert 'class="nav-toggle"' in text
        assert 'aria-controls="primary-nav"' in text
        assert 'aria-expanded="false"' in text
        assert 'id="primary-nav"' in text

    script = (WEBSITE_DIR / "assets" / "site.js").read_text(encoding="utf-8")
    assert 'document.documentElement.classList.add("js")' in script
    assert 'navToggle.setAttribute("aria-expanded"' in script
    assert 'event.key === "Escape"' in script
