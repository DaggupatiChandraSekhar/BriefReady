
import {
  ArrowRight,
  ArrowUpRight,
  CheckCircle2,
  FileSearch,
  FileText,
  ListChecks,
  MessageSquareText,
  ShieldCheck,
  Sparkles,
  Target,
  Workflow,
  Zap
} from "lucide-react";

interface LandingPageProps {
  onLaunch: () => void;
}

const features = [
  {
    icon: FileSearch,
    title: "Understand every request",
    description:
      "Break down informal client messages into clear project requirements and important details."
  },
  {
    icon: Target,
    title: "Find missing information",
    description:
      "Identify unclear expectations, missing specifications and decisions that need attention."
  },
  {
    icon: ShieldCheck,
    title: "Validate with evidence",
    description:
      "Connect findings to the original request so important observations remain traceable."
  },
  {
    icon: MessageSquareText,
    title: "Ask better questions",
    description:
      "Prepare relevant follow-up questions before development or project execution begins."
  },
  {
    icon: FileText,
    title: "Create structured briefs",
    description:
      "Turn scattered requirements into an organised, editable project brief."
  },
  {
    icon: ListChecks,
    title: "Stay project-ready",
    description:
      "Use a practical checklist to keep deliverables and decisions organised."
  }
];

const steps = [
  {
    number: "01",
    title: "Paste the request",
    description:
      "Start with a client message, project idea or informal requirement."
  },
  {
    number: "02",
    title: "Review the analysis",
    description:
      "Explore confirmed details, unclear points and missing information."
  },
  {
    number: "03",
    title: "Build your brief",
    description:
      "Prepare a structured brief, follow-up questions and action checklist."
  }
];

export default function LandingPage({ onLaunch }: LandingPageProps) {
  return (
    <>
      <section className="landing-hero">
        <div className="hero-background-shape hero-shape-one" />
        <div className="hero-background-shape hero-shape-two" />

        <div className="landing-container hero-layout">
          <div className="hero-copy">
            <div className="hero-label">
              <Sparkles size={15} />
              SMARTER PROJECT PLANNING STARTS HERE
            </div>

            <h1>
              Turn unclear requests into{" "}
              <span>project-ready briefs.</span>
            </h1>

            <p className="hero-description">
              Understand what your client really needs.
              Discover missing details, clarify expectations
              and organise your next project with BriefReady.
            </p>

            <div className="hero-actions">
              <button className="hero-primary" onClick={onLaunch}>
                Analyse a request
                <ArrowRight size={18} />
              </button>

              <a className="hero-secondary" href="#how-it-works">
                See how it works
                <ArrowUpRight size={17} />
              </a>
            </div>

            <div className="hero-points">
              <span><CheckCircle2 size={16} /> Structured analysis</span>
              <span><CheckCircle2 size={16} /> Editable project brief</span>
            </div>
          </div>

          <div className="hero-visual">
            <div className="preview-window">
              <div className="preview-topbar">
                <div className="preview-dots">
                  <i /><i /><i />
                </div>
                <span>BRIEFREADY WORKSPACE</span>
                <Sparkles size={16} />
              </div>

              <div className="preview-content">
                <div className="preview-welcome">
                  <div>
                    <span className="preview-overline">PROJECT OVERVIEW</span>
                    <h3>Website redesign</h3>
                    <p>Sample analysis preview</p>
                  </div>
                  <span className="preview-ai"><Sparkles size={14} /> AI Review</span>
                </div>

                <div className="preview-summary">
                  <div>
                    <span>Confirmed</span>
                    <strong>04</strong>
                    <small>Requirements</small>
                  </div>
                  <div>
                    <span>Unclear</span>
                    <strong>02</strong>
                    <small>Need review</small>
                  </div>
                  <div>
                    <span>Missing</span>
                    <strong>03</strong>
                    <small>Need details</small>
                  </div>
                </div>

                <div className="preview-section-title">
                  <span>Requirement review</span>
                  <span>Sample data</span>
                </div>

                <div className="preview-item">
                  <span className="preview-status status-green"><CheckCircle2 size={14} /></span>
                  <div>
                    <strong>Website homepage</strong>
                    <small>Homepage is requested</small>
                  </div>
                  <span className="preview-tag green-tag">Confirmed</span>
                </div>

                <div className="preview-item">
                  <span className="preview-status status-orange"><Target size={14} /></span>
                  <div>
                    <strong>Design preferences</strong>
                    <small>Visual direction needs clarity</small>
                  </div>
                  <span className="preview-tag orange-tag">Unclear</span>
                </div>

                <div className="preview-item">
                  <span className="preview-status status-red"><MessageSquareText size={14} /></span>
                  <div>
                    <strong>Project budget</strong>
                    <small>Not included in the request</small>
                  </div>
                  <span className="preview-tag red-tag">Missing</span>
                </div>

                <div className="preview-bottom">
                  <div>
                    <ListChecks size={17} />
                    <span>Project checklist</span>
                  </div>
                  <span>Ready to review <ArrowRight size={14} /></span>
                </div>
              </div>
            </div>

            <div className="floating-note note-top">
              <span className="floating-icon"><Zap size={17} /></span>
              <div><strong>Clearer requirements</strong><small>Less guesswork</small></div>
            </div>

            <div className="floating-note note-bottom">
              <span className="floating-icon purple-icon"><ShieldCheck size={17} /></span>
              <div><strong>Evidence-based review</strong><small>Trace every finding</small></div>
            </div>
          </div>
        </div>

        <div className="hero-bottom">
          <span>FROM CLIENT REQUEST</span>
          <ArrowRight size={17} />
          <span>TO PROJECT CLARITY</span>
          <ArrowRight size={17} />
          <span>TO A STRUCTURED BRIEF</span>
        </div>
      </section>

      <section className="landing-section features-section" id="features">
        <div className="landing-container">
          <div className="section-heading">
            <span className="section-eyebrow">WHAT BRIEFREADY DOES</span>
            <h2>Everything starts with a <span>clear understanding.</span></h2>
            <p>
              Move from scattered client instructions to an organised
              foundation for your next project.
            </p>
          </div>

          <div className="feature-grid">
            {features.map((feature) => {
              const Icon = feature.icon;

              return (
                <article className="feature-card" key={feature.title}>
                  <div className="feature-icon"><Icon size={23} /></div>
                  <h3>{feature.title}</h3>
                  <p>{feature.description}</p>
                  <span className="feature-arrow"><ArrowUpRight size={18} /></span>
                </article>
              );
            })}
          </div>
        </div>
      </section>

      <section className="landing-section workflow-section" id="how-it-works">
        <div className="landing-container">
          <div className="section-heading">
            <span className="section-eyebrow">A SIMPLE WORKFLOW</span>
            <h2>From request to ready. <span>In three steps.</span></h2>
            <p>A straightforward workflow to help you prepare before work begins.</p>
          </div>

          <div className="steps-grid">
            {steps.map((step, index) => (
              <article className="step-card" key={step.number}>
                <div className="step-number">{step.number}</div>
                <div className="step-line" />
                <h3>{step.title}</h3>
                <p>{step.description}</p>
                {index < 2 && <ArrowRight className="step-arrow" size={20} />}
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="landing-section about-section" id="about">
        <div className="landing-container about-layout">
          <div className="about-symbol">
            <div className="about-symbol-card">
              <Workflow size={54} />
              <span>BR</span>
            </div>
            <div className="about-decoration decoration-one" />
            <div className="about-decoration decoration-two" />
          </div>

          <div className="about-copy">
            <span className="section-eyebrow">WHY BRIEFREADY</span>
            <h2>Good projects begin with <span>good questions.</span></h2>
            <p>
              A project request may sound simple, but important details
              can be hidden between the lines. BriefReady helps organise
              those details before they become project problems.
            </p>
            <p>
              The goal is simple: make requirements easier to understand,
              review and turn into actionable project plans.
            </p>
            <button className="hero-primary" onClick={onLaunch}>
              Explore the workspace <ArrowRight size={18} />
            </button>
          </div>
        </div>
      </section>

      <section className="landing-cta" id="contact">
        <div className="landing-container cta-content">
          <div>
            <span className="section-eyebrow">READY TO GET STARTED?</span>
            <h2>Make your next project clearer from day one.</h2>
            <p>Start with a request. Finish with a structured brief.</p>
          </div>
          <button className="cta-button" onClick={onLaunch}>
            Launch BriefReady <ArrowRight size={18} />
          </button>
        </div>
      </section>
    </>
  );
}
