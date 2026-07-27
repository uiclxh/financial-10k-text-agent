"""Build the two-page admissions application brief for the portfolio website."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = (
    PROJECT_ROOT
    / "output"
    / "pdf"
    / "financial-10k-text-agent-application-brief.pdf"
)
APPLICATION_DOCS = PROJECT_ROOT / "docs" / "application_materials"
WEBSITE_ASSETS = PROJECT_ROOT / "website" / "assets"
PUBLISHED_PDF_NAME = "financial-10k-text-agent-application-brief.pdf"
PUBLISHED_ZIP_NAME = "financial-10k-text-agent-application-kit.zip"

NAVY = colors.HexColor("#0F2A43")
INK = colors.HexColor("#0F172A")
SLATE = colors.HexColor("#475569")
MUTED = colors.HexColor("#64748B")
BORDER = colors.HexColor("#DCE5EE")
PANEL = colors.HexColor("#F1F5F9")
CYAN = colors.HexColor("#0E7490")
CYAN_SOFT = colors.HexColor("#E0F2FE")
GREEN = colors.HexColor("#166534")
GREEN_SOFT = colors.HexColor("#DCFCE7")
AMBER = colors.HexColor("#B45309")
AMBER_SOFT = colors.HexColor("#FEF3C7")
WHITE = colors.white


def _register_fonts() -> tuple[str, str]:
    """Use a bundled/system sans font when available, with Helvetica fallback."""

    candidates = [
        Path("C:/Windows/Fonts/aptos.ttf"),
        Path("C:/Windows/Fonts/calibri.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
    ]
    bold_candidates = [
        Path("C:/Windows/Fonts/aptos-bold.ttf"),
        Path("C:/Windows/Fonts/calibrib.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
    ]
    regular = next((path for path in candidates if path.is_file()), None)
    bold = next((path for path in bold_candidates if path.is_file()), None)
    if regular and bold:
        pdfmetrics.registerFont(TTFont("ApplicationSans", str(regular)))
        pdfmetrics.registerFont(TTFont("ApplicationSans-Bold", str(bold)))
        return "ApplicationSans", "ApplicationSans-Bold"
    return "Helvetica", "Helvetica-Bold"


FONT, FONT_BOLD = _register_fonts()


def _styles() -> dict[str, ParagraphStyle]:
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "Title",
            parent=base["Title"],
            fontName=FONT_BOLD,
            fontSize=27,
            leading=30,
            textColor=INK,
            alignment=TA_LEFT,
            spaceAfter=7,
        ),
        "page_title": ParagraphStyle(
            "PageTitle",
            parent=base["Title"],
            fontName=FONT_BOLD,
            fontSize=21,
            leading=24,
            textColor=INK,
            alignment=TA_LEFT,
            spaceAfter=8,
        ),
        "subtitle": ParagraphStyle(
            "Subtitle",
            parent=base["BodyText"],
            fontName=FONT,
            fontSize=10.2,
            leading=14,
            textColor=SLATE,
            spaceAfter=7,
        ),
        "eyebrow": ParagraphStyle(
            "Eyebrow",
            parent=base["BodyText"],
            fontName=FONT_BOLD,
            fontSize=7.5,
            leading=9,
            textColor=CYAN,
            spaceAfter=4,
        ),
        "heading": ParagraphStyle(
            "Heading",
            parent=base["Heading2"],
            fontName=FONT_BOLD,
            fontSize=12.5,
            leading=15,
            textColor=INK,
            spaceBefore=4,
            spaceAfter=6,
        ),
        "body": ParagraphStyle(
            "Body",
            parent=base["BodyText"],
            fontName=FONT,
            fontSize=8.6,
            leading=12,
            textColor=SLATE,
            spaceAfter=5,
        ),
        "body_tight": ParagraphStyle(
            "BodyTight",
            parent=base["BodyText"],
            fontName=FONT,
            fontSize=8.1,
            leading=10.8,
            textColor=SLATE,
            spaceAfter=3,
        ),
        "bullet": ParagraphStyle(
            "Bullet",
            parent=base["BodyText"],
            fontName=FONT,
            fontSize=8.1,
            leading=10.7,
            leftIndent=10,
            firstLineIndent=-7,
            bulletIndent=0,
            textColor=SLATE,
            spaceAfter=2,
        ),
        "metric_number": ParagraphStyle(
            "MetricNumber",
            parent=base["BodyText"],
            fontName=FONT_BOLD,
            fontSize=17,
            leading=18,
            textColor=INK,
            alignment=TA_CENTER,
            spaceAfter=2,
        ),
        "metric_label": ParagraphStyle(
            "MetricLabel",
            parent=base["BodyText"],
            fontName=FONT,
            fontSize=6.8,
            leading=8,
            textColor=MUTED,
            alignment=TA_CENTER,
        ),
        "card_label": ParagraphStyle(
            "CardLabel",
            parent=base["BodyText"],
            fontName=FONT_BOLD,
            fontSize=7.2,
            leading=9,
            textColor=CYAN,
            spaceAfter=3,
        ),
        "card_body": ParagraphStyle(
            "CardBody",
            parent=base["BodyText"],
            fontName=FONT,
            fontSize=8,
            leading=10.5,
            textColor=SLATE,
        ),
        "small": ParagraphStyle(
            "Small",
            parent=base["BodyText"],
            fontName=FONT,
            fontSize=7,
            leading=9,
            textColor=MUTED,
        ),
        "link": ParagraphStyle(
            "Link",
            parent=base["BodyText"],
            fontName=FONT_BOLD,
            fontSize=7.4,
            leading=10,
            textColor=CYAN,
        ),
    }


STYLES = _styles()


def para(text: str, style: str = "body") -> Paragraph:
    return Paragraph(text, STYLES[style])


def bullet(text: str) -> Paragraph:
    return Paragraph(f"&bull;&nbsp; {text}", STYLES["bullet"])


def metric_card(number: str, label: str) -> Table:
    card = Table(
        [[para(number, "metric_number")], [para(label, "metric_label")]],
        colWidths=[1.57 * inch],
    )
    card.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), PANEL),
                ("BOX", (0, 0), (-1, -1), 0.7, BORDER),
                ("ROUNDEDCORNERS", [7]),
                ("TOPPADDING", (0, 0), (-1, 0), 8),
                ("BOTTOMPADDING", (0, 1), (-1, -1), 8),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    return card


def statement_card(
    label: str,
    title: str,
    body: str,
    background: colors.Color,
    accent: colors.Color,
) -> Table:
    content = [
        para(label.upper(), "card_label"),
        Paragraph(
            title,
            ParagraphStyle(
                f"{label}Title",
                fontName=FONT_BOLD,
                fontSize=10,
                leading=12,
                textColor=INK,
                spaceAfter=4,
            ),
        ),
        para(body, "card_body"),
    ]
    card = Table([[content]], colWidths=[3.6 * inch])
    card.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), background),
                ("BOX", (0, 0), (-1, -1), 0.8, accent),
                ("LEFTPADDING", (0, 0), (-1, -1), 11),
                ("RIGHTPADDING", (0, 0), (-1, -1), 11),
                ("TOPPADDING", (0, 0), (-1, -1), 9),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
            ]
        )
    )
    return card


def info_box(label: str, text: str, background: colors.Color = CYAN_SOFT) -> Table:
    content = [
        para(label.upper(), "card_label"),
        para(text, "card_body"),
    ]
    box = Table([[content]], colWidths=[7.1 * inch])
    box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), background),
                ("BOX", (0, 0), (-1, -1), 0.7, BORDER),
                ("LEFTPADDING", (0, 0), (-1, -1), 12),
                ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    return box


def page_decoration(canvas, document) -> None:
    canvas.saveState()
    width, height = letter
    canvas.setFillColor(NAVY)
    canvas.rect(0, height - 14, width, 14, fill=1, stroke=0)
    canvas.setFont(FONT_BOLD, 7)
    canvas.setFillColor(CYAN)
    canvas.drawString(document.leftMargin, 23, "FINANCIAL 10-K TEXT AGENT")
    canvas.setFont(FONT, 7)
    canvas.setFillColor(MUTED)
    canvas.drawRightString(
        width - document.rightMargin,
        23,
        f"APPLICATION BRIEF  |  {canvas.getPageNumber()} / 2",
    )
    canvas.setStrokeColor(BORDER)
    canvas.setLineWidth(0.5)
    canvas.line(document.leftMargin, 32, width - document.rightMargin, 32)
    canvas.restoreState()


def build_story() -> list:
    story: list = []

    story.extend(
        [
            para("APPLICATION PROJECT BRIEF  /  XIHANG LIN", "eyebrow"),
            para("Financial 10-K Text Agent", "title"),
            para(
                "Auditable financial NLP research connecting SEC disclosures to "
                "out-of-sample volatility-ranking evidence.",
                "subtitle",
            ),
            para(
                '<link href="https://www.filingfactor.tech/">filingfactor.tech</link>'
                ' &nbsp;&nbsp;|&nbsp;&nbsp; '
                '<link href="https://github.com/uiclxh/financial-10k-text-agent">'
                "github.com/uiclxh/financial-10k-text-agent</link>",
                "link",
            ),
            Spacer(1, 6),
            HRFlowable(width="100%", thickness=1, color=BORDER),
            Spacer(1, 8),
            para("THE QUESTION", "eyebrow"),
            para(
                "Do SEC 10-K disclosures contain information that helps rank firms "
                "by their future 20-day realized volatility?",
                "heading",
            ),
            para(
                "I designed and built an end-to-end Python research pipeline linking "
                "filing acceptance timestamps, Item-level text, forward labels, "
                "rolling temporal splits, train-window-only features, model "
                "evaluation, and automated audit artifacts.",
                "body",
            ),
            Spacer(1, 4),
        ]
    )

    metrics = Table(
        [
            [
                metric_card("500", "SEC 10-K filings"),
                metric_card("8,133", "OOS prediction records"),
                metric_card("0.2395", "Primary Rank IC"),
                metric_card("0", "Critical audit failures"),
            ]
        ],
        colWidths=[1.75 * inch] * 4,
        hAlign="LEFT",
    )
    metrics.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    story.extend([metrics, Spacer(1, 9)])

    claims = Table(
        [
            [
                statement_card(
                    "Supported",
                    "Volatility ranking",
                    "The preregistered combined-text Ridge specification achieved "
                    "a positive OOS Rank IC of <b>0.2395</b> (raw p = 0.00067).",
                    GREEN_SOFT,
                    colors.HexColor("#86EFAC"),
                ),
                statement_card(
                    "Not established",
                    "Tradable alpha",
                    "The preregistered portfolio test was not significant. Rank IC "
                    "measures ordering, not point accuracy or investment profit.",
                    AMBER_SOFT,
                    colors.HexColor("#FCD34D"),
                ),
            ]
        ],
        colWidths=[3.55 * inch, 3.55 * inch],
    )
    claims.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (0, -1), 5),
                ("LEFTPADDING", (1, 0), (1, -1), 5),
                ("RIGHTPADDING", (1, 0), (-1, -1), 0),
            ]
        )
    )
    story.extend([claims, Spacer(1, 9), para("WHAT I BUILT", "eyebrow")])

    built_left = [
        bullet("<b>Data provenance:</b> SEC acceptance times, document IDs, and hashes."),
        bullet("<b>Parsing:</b> Item-level sections, quality flags, and manual review."),
        bullet("<b>Forward labels:</b> volatility and abnormal-return targets."),
        bullet("<b>Temporal design:</b> rolling train/validation/test windows plus embargo."),
    ]
    built_right = [
        bullet("<b>Text features:</b> Loughran-McDonald and train-only TF-IDF/SVD."),
        bullet("<b>Evaluation:</b> Rank IC, ablation, industry-neutral diagnostics."),
        bullet("<b>Inference:</b> clustered bootstrap and multiple-testing controls."),
        bullet("<b>Reproducibility:</b> manifests, audits, reports, tests, and CI."),
    ]
    built_table = Table(
        [[built_left, built_right]],
        colWidths=[3.55 * inch, 3.55 * inch],
    )
    built_table.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("BACKGROUND", (0, 0), (-1, -1), PANEL),
                ("BOX", (0, 0), (-1, -1), 0.7, BORDER),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, BORDER),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    story.extend(
        [
            built_table,
            Spacer(1, 8),
            info_box(
                "Why it matters",
                "The project demonstrates research ownership beyond model fitting: "
                "defining an investable-time information set, preventing leakage, "
                "evaluating uncertainty, publishing failure cases, and separating "
                "predictive evidence from an unsupported economic claim.",
            ),
            Spacer(1, 7),
            para(
                "<b>Evidence boundary:</b> applied-grade public-source experiment; "
                "fixed 50-company panel; mixed FMP/Yahoo market data; four OOS split "
                "clusters. The SSRN manuscript is a working paper, not a peer-reviewed "
                "publication.",
                "small",
            ),
            PageBreak(),
        ]
    )

    story.extend(
        [
            para("APPLICATION-READY COPY  /  ADAPT TO EACH PROGRAMME", "eyebrow"),
            para("From project evidence to application materials", "page_title"),
            info_box(
                "Recommended use",
                "Use 1-2 CV bullets, adapt the SOP paragraph to the target curriculum, "
                "and use the interview answer as a structure rather than a memorized "
                "script. Attach this brief only when optional supporting work is accepted.",
            ),
            Spacer(1, 9),
            para("CV - COMPACT TWO-BULLET VERSION", "eyebrow"),
            bullet(
                "Designed and implemented an auditable Python pipeline linking "
                "<b>500 SEC 10-K filings</b> to forward 20-day realized-volatility "
                "labels using acceptance timestamps, rolling temporal splits, and a "
                "20-trading-day embargo."
            ),
            bullet(
                "Built train-window-only financial-text features and evaluated a "
                "preregistered Ridge specification with Rank IC, feature ablation, "
                "clustered bootstrap inference, and leakage/coverage audits; obtained "
                "a <b>0.2395 OOS Rank IC</b> while explicitly reporting that tradable "
                "alpha was not established."
            ),
            Spacer(1, 7),
            para("SOP PARAGRAPH - QUANTITATIVE FINANCE / FINANCIAL ENGINEERING", "eyebrow"),
            para(
                "In the Financial 10-K Text Agent project, I designed an empirical "
                "pipeline to test whether annual-report disclosures contain "
                "forward-looking information about firm risk. I linked SEC acceptance "
                "timestamps to future 20-day realized-volatility labels, enforced "
                "rolling train/validation/test splits with an embargo, and fitted text "
                "representations only inside each training window. I then evaluated "
                "the models using Rank IC, feature ablation, industry-neutral "
                "diagnostics, clustered bootstrap inference, and automated leakage "
                "checks. The preregistered Ridge specification produced positive "
                "out-of-sample volatility-ranking evidence, while the portfolio test "
                "did not establish tradable alpha. Learning to distinguish a "
                "statistically interesting signal from an investable claim strengthened "
                "my interest in rigorous quantitative research, especially the "
                "interaction between financial data design, model validation, and risk "
                "measurement.",
                "body_tight",
            ),
            Spacer(1, 7),
            para("INTERVIEW - APPROXIMATELY 60 SECONDS", "eyebrow"),
            para(
                "I built the Financial 10-K Text Agent to answer a narrow question: "
                "does the language in a 10-K help rank firms by future volatility? I "
                "created the full pipeline, from SEC filing timestamps and section "
                "parsing to forward labels, rolling temporal splits, text features, "
                "models, and audit reports. The main methodological rule was that every "
                "feature had to be available at prediction time, so TF-IDF and SVD were "
                "fitted only on each training window and I used a 20-day embargo around "
                "the forward label. The preregistered Ridge model achieved a positive "
                "out-of-sample Rank IC of 0.2395, but the portfolio test did not show "
                "tradable alpha. The most important lesson was not the headline number; "
                "it was learning to separate prediction, statistical uncertainty, and "
                "an economic trading claim.",
                "body_tight",
            ),
            Spacer(1, 7),
        ]
    )

    evidence_left = [
        para("PUBLIC EVIDENCE", "eyebrow"),
        para(
            '<link href="https://www.filingfactor.tech/results.html#filing-trace">'
            "Filing-to-prediction trace</link>",
            "link",
        ),
        para(
            '<link href="https://github.com/uiclxh/financial-10k-text-agent/tree/main/'
            'docs/results/50_company_public_fmp_alpha_2016_2025_v4">'
            "v4 result package</link>",
            "link",
        ),
        para(
            '<link href="https://github.com/uiclxh/financial-10k-text-agent/blob/main/'
            'docs/results/50_company_public_fmp_alpha_2016_2025_v4/audit_report.json">'
            "Published audit report</link>",
            "link",
        ),
        para(
            '<link href="https://ssrn.com/abstract=6974978">'
            "SSRN working-paper record</link>",
            "link",
        ),
    ]
    avoid_right = [
        para("DO NOT OVERSTATE", "eyebrow"),
        bullet("Do not call the SSRN manuscript peer reviewed."),
        bullet("Do not describe the project as a profitable strategy."),
        bullet("Do not claim survivorship-free or institutional-grade data."),
        bullet("Do not equate Rank IC with point-forecast accuracy."),
    ]
    evidence_table = Table(
        [[evidence_left, avoid_right]],
        colWidths=[3.55 * inch, 3.55 * inch],
    )
    evidence_table.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("BACKGROUND", (0, 0), (0, 0), CYAN_SOFT),
                ("BACKGROUND", (1, 0), (1, 0), AMBER_SOFT),
                ("BOX", (0, 0), (-1, -1), 0.7, BORDER),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, BORDER),
                ("LEFTPADDING", (0, 0), (-1, -1), 11),
                ("RIGHTPADDING", (0, 0), (-1, -1), 11),
                ("TOPPADDING", (0, 0), (-1, -1), 9),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    story.extend(
        [
            KeepTogether(evidence_table),
            Spacer(1, 7),
            para(
                "Full editable copy blocks and the evidence map are included in the "
                "downloadable application kit at filingfactor.tech/application.html.",
                "small",
            ),
        ]
    )
    return story


def build_pdf(output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    document = SimpleDocTemplate(
        str(output_path),
        pagesize=letter,
        rightMargin=0.7 * inch,
        leftMargin=0.7 * inch,
        topMargin=0.52 * inch,
        bottomMargin=0.55 * inch,
        title="Financial 10-K Text Agent - Application Brief",
        author="Xihang Lin",
        subject="Two-page project brief for taught-master's applications",
        creator="financial-10k-text-agent",
    )
    document.build(
        build_story(),
        onFirstPage=page_decoration,
        onLaterPages=page_decoration,
    )
    return output_path


def publish_application_kit(source_pdf: Path) -> tuple[Path, Path, Path]:
    """Copy the final PDF to public locations and build the downloadable ZIP."""

    docs_pdf = APPLICATION_DOCS / PUBLISHED_PDF_NAME
    website_pdf = WEBSITE_ASSETS / PUBLISHED_PDF_NAME
    website_zip = WEBSITE_ASSETS / PUBLISHED_ZIP_NAME
    APPLICATION_DOCS.mkdir(parents=True, exist_ok=True)
    WEBSITE_ASSETS.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source_pdf, docs_pdf)
    shutil.copy2(source_pdf, website_pdf)

    kit_files = [
        APPLICATION_DOCS / "README.md",
        APPLICATION_DOCS / "application_project_brief.md",
        APPLICATION_DOCS / "application_copy_blocks.md",
        APPLICATION_DOCS / "evidence_index.md",
        docs_pdf,
    ]
    missing = [path for path in kit_files if not path.is_file()]
    if missing:
        raise FileNotFoundError(f"Application-kit source files missing: {missing}")
    with ZipFile(website_zip, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for path in kit_files:
            archive.write(path, arcname=path.name)
    return docs_pdf, website_pdf, website_zip


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"Output PDF path (default: {DEFAULT_OUTPUT})",
    )
    parser.add_argument(
        "--publish",
        action="store_true",
        help="Copy the PDF into docs/website and rebuild the downloadable ZIP.",
    )
    args = parser.parse_args()
    result = build_pdf(args.output.resolve())
    print(result)
    if args.publish:
        for published_path in publish_application_kit(result):
            print(published_path)


if __name__ == "__main__":
    main()
