from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    PageTemplate,
    Paragraph,
    Spacer,
    HRFlowable,
)


OUTPUT = "output/pdf/MuradHajiyev-Resume-Updated.pdf"


class BulletList:
    def __init__(self, items, style):
        self.items = items
        self.style = style

    def flowables(self):
        return [Paragraph(f"<bullet>&bull;</bullet>{item}", self.style) for item in self.items]


def build():
    doc = BaseDocTemplate(
        OUTPUT,
        pagesize=letter,
        leftMargin=0.62 * inch,
        rightMargin=0.62 * inch,
        topMargin=0.43 * inch,
        bottomMargin=0.42 * inch,
        title="Murad Hajiyev Resume",
        author="Murad Hajiyev",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    doc.addPageTemplates(PageTemplate(id="resume", frames=[frame]))

    base = getSampleStyleSheet()
    body = ParagraphStyle(
        "Body", parent=base["BodyText"], fontName="Helvetica", fontSize=8.7,
        leading=10.6, spaceAfter=3.8, textColor=colors.HexColor("#171717"),
    )
    summary = ParagraphStyle("Summary", parent=body, fontSize=9.15, leading=11.2, alignment=TA_CENTER, spaceAfter=5)
    name = ParagraphStyle("Name", parent=body, fontName="Helvetica-Bold", fontSize=16, leading=18, alignment=TA_CENTER, spaceAfter=1)
    contact = ParagraphStyle("Contact", parent=body, fontSize=8.5, leading=10, alignment=TA_CENTER, spaceAfter=4)
    headline = ParagraphStyle("Headline", parent=body, fontName="Helvetica-Bold", fontSize=10.7, leading=12.5, alignment=TA_CENTER, spaceBefore=3, spaceAfter=3)
    section = ParagraphStyle("Section", parent=body, fontName="Helvetica-Bold", fontSize=10.3, leading=12, alignment=TA_CENTER, spaceBefore=1, spaceAfter=2)
    role = ParagraphStyle("Role", parent=body, fontSize=9.2, leading=11, spaceBefore=4, spaceAfter=1.5)
    intro = ParagraphStyle("Intro", parent=body, fontSize=8.7, leading=10.5, spaceBefore=1, spaceAfter=3)
    bullet = ParagraphStyle(
        "Bullet", parent=body, fontSize=8.45, leading=10.15, leftIndent=15,
        firstLineIndent=-8, bulletIndent=4, spaceAfter=1.5,
    )
    tech = ParagraphStyle("Tech", parent=body, fontSize=8.15, leading=9.8, spaceBefore=2, spaceAfter=3)

    story = []
    story += [
        Paragraph("MURAD HAJIYEV", name),
        Paragraph("Tampa, Florida", contact),
        Paragraph(
            "(641) 819-8238 &bull; <link href='https://murad.page' color='#1554B8'>murad.page</link> &bull; "
            "<link href='mailto:hajiyev.murad1@gmail.com' color='#1554B8'>hajiyev.murad1@gmail.com</link> &bull; "
            "<link href='https://www.linkedin.com/in/muradhajiyev' color='#1554B8'>linkedin.com/in/muradhajiyev</link>",
            contact,
        ),
        Paragraph("Backend, Platform &amp; AI Engineer", headline),
        Paragraph(
            "Senior Backend and Platform Engineer with 10+ years of experience designing distributed systems, cloud infrastructure, and high-throughput services. Built and operated a Tier-0 OCI datastore processing millions of requests per second. Experienced in Java, Go, Kubernetes, distributed data platforms, system architecture, and technical leadership.",
            summary,
        ),
        HRFlowable(width="100%", thickness=0.8, color=colors.black, spaceBefore=1, spaceAfter=3),
        Paragraph("TECHNICAL SKILLS", section),
        Paragraph("<b>Languages:</b> Java 17+, Go, Python, SQL; additional experience with PHP and C#", body),
        Paragraph("<b>Frontend:</b> React, Angular, JavaScript, HTML, CSS", body),
        Paragraph("<b>Backend:</b> Spring Boot, Dropwizard, Go net/http, Gin, gRPC, Protocol Buffers, goroutines, distributed systems", body),
        Paragraph("<b>Cloud &amp; Infrastructure:</b> OCI, AWS, Kubernetes, Docker, Terraform, Ansible, Jenkins", body),
        Paragraph("<b>Data &amp; Messaging:</b> Oracle, PostgreSQL, MySQL, Kafka, RabbitMQ, Redis", body),
        Paragraph("<b>Observability &amp; Testing:</b> Prometheus, Grafana, ELK, JUnit 5, TDD", body),
        HRFlowable(width="100%", thickness=0.8, color=colors.black, spaceBefore=1, spaceAfter=3),
        Paragraph("PROFESSIONAL EXPERIENCE", section),
    ]

    jobs = [
        {
            "header": "<b>ORACLE</b> - Austin, Texas<br/><b>Senior Member of Technical Staff (Senior Software Engineer)</b> | Jan 2021 - Apr 2026",
            "intro": "Built and operated a Tier-0 distributed NoSQL datastore for OCI control-plane services, sustaining millions of requests per second with high availability and low latency.",
            "bullets": [
                "Owned distributed-datastore enhancements end to end during the final three years of tenure, leading architecture reviews, implementation, rollout, and production operations.",
                "Automated infrastructure provisioning, application deployment, and validation for OCI's region-build program, replacing a months-long manually coordinated process with repeatable deployments triggered by region-readiness signals.",
                "Reduced region-build engineering effort and deployment failures by eliminating manual handoffs and standardizing infrastructure and application delivery.",
                "Implemented data sharding across multiple partitions to remove single-table bottlenecks and improve scalability and latency for high-volume tenants.",
                "Designed cost-based throttling that weighted requests by actual resource consumption, primarily payload size, instead of applying a uniform request count.",
                "Introduced per-tenant usage budgets with rolling-window enforcement, reducing misuse, production incidents, recurring operational issues, and on-call load.",
                "Authored design documents and runbooks, led incident investigations and root-cause analysis, and collaborated with distributed teams across countries and time zones.",
                "Interviewed candidates and onboarded engineers while contributing to design reviews, code reviews, and operational knowledge sharing.",
            ],
            "tech": "Java 17+, Go, Python, Spring Boot, Kubernetes, Terraform, Ansible, Oracle Database/PL/SQL, Docker, Oracle Cloud Infrastructure (OCI)",
        },
        {
            "header": "<b>KFORCE - Ford Motor Company (Contract)</b> - Tampa, Florida<br/><b>Java Software Engineer</b> | Oct 2020 - Dec 2020",
            "intro": "Developed cloud-based telemetry and automated-testing capabilities for Ford's autonomous-vehicle and Transportation-as-a-Service initiatives.",
            "bullets": [
                "Built Java and Spring Boot services that ingested, processed, and distributed autonomous-vehicle performance metrics across AWS-based systems.",
                "Enhanced an automated testing platform used to validate system behavior and assess transportation-software performance and reliability.",
                "Connected event-driven components with AWS Lambda, SQS, and SNS to route telemetry and operational metrics through distributed workflows.",
                "Partnered with autonomous-vehicle engineers to analyze test results, support validation workflows, and deliver updates through containerized CI/CD pipelines.",
            ],
            "tech": "Java, Go, Spring Boot, AWS Lambda, Amazon SQS, Amazon SNS, React, JavaScript, Docker, Kubernetes, Jenkins, Git",
        },
        {
            "header": "<b>CERTOCLAV STERILIZER GMBH</b> - Linz, Austria<br/><b>Research and Development Team Lead</b> | May 2019 - Nov 2019",
            "intro": "Led the modernization of CertoClav's cloud-connected laboratory-device platform across device integration, mobile apps, backend services, and administration tools.",
            "bullets": [
                "Architected a new generation of laboratory-device software connecting Android-based devices to Spring Boot cloud services and a web administration portal.",
                "Split the platform into coordinated backend, mobile, web, and device-integration workstreams, clarifying ownership and delivery across the team.",
                "Created the engineering interview process, interviewed candidates, hired developers, and helped establish the structure of the growing team.",
                "Led sprint planning, technical design discussions, code reviews, and engineering standards across the software development lifecycle.",
                "Directed development of a reusable CertoClav integration library for current and future laboratory-device applications.",
            ],
            "tech": "Java, Spring Boot, Angular, Android, C#, Xamarin, Electron, JavaScript, AWS, Jenkins, Git",
        },
        {
            "header": "<b>ATL TECH</b> - Baku, Azerbaijan<br/><b>Senior Software Engineer</b> | Jan 2016 - May 2019",
            "intro": "Advanced from intern to Senior Software Engineer while delivering cloud communications, contact-center, and CRM products from architecture through production.",
            "bullets": [
                "Designed and delivered a multi-tenant, cloud-based contact-center platform adopted by 40+ companies to manage daily customer communications.",
                "Built a predictive dialer and CRM used by 100+ agents, automating outbound calls and routing answered calls to available agents for a major debt-collection company.",
                "Developed multithreaded VoIP capabilities with FreeSWITCH, WebRTC, and SIP to support concurrent calls and browser-based communications.",
                "Contributed across the full lifecycle, including system architecture, technical designs, backend services, web applications, and production delivery.",
                "Led summer internship programs and mentored 50+ interns through technical instruction, project guidance, code reviews, and career development.",
                "Helped evolve distributed services using Spring Boot, service discovery, load balancing, PostgreSQL, Redis, and AWS infrastructure.",
            ],
            "tech": "Java, Spring Boot, PHP, Laravel, FreeSWITCH, WebRTC, SIP.js, Angular, PostgreSQL, Redis, AWS, Netflix Eureka, Python, Maven, Apache, Git, Jira, Android, iOS",
        },
    ]

    for job in jobs:
        role_block = [Paragraph(job["header"], role), Paragraph(job["intro"], intro)]
        role_block.extend(BulletList(job["bullets"], bullet).flowables())
        role_block.append(Paragraph(f"<b>Technologies:</b> {job['tech']}", tech))
        story.append(KeepTogether(role_block))

    story += [
        HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#777777"), spaceBefore=1, spaceAfter=3),
        Paragraph("EDUCATION", section),
        Paragraph("<b>M.S. in Computer Science</b>, Maharishi International University - Iowa, USA | 2022<br/>GPA: 4.0 | Outstanding Student Award", body),
        Spacer(1, 2),
        Paragraph("<b>M.S. in Computer Science</b>, Baku State University - Baku, Azerbaijan<br/><b>B.S. in Computer Science</b>, Baku State University - Baku, Azerbaijan", body),
    ]
    doc.build(story)


if __name__ == "__main__":
    build()
