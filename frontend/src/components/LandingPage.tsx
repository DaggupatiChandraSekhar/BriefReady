import { ArrowRight, Sparkles } from "lucide-react";

interface LandingPageProps {
  onLaunch: () => void;
}

export default function LandingPage({ onLaunch }: LandingPageProps) {
  return (
    <main className="landing-page">
      <section style={{ maxWidth: "850px", margin: "auto", textAlign: "center", padding: "60px 24px" }}>
        <Sparkles size={32} color="#635bdb" />

        <h1 style={{ fontSize: "clamp(36px, 6vw, 64px)", fontWeight: 800, marginTop: "24px" }}>
          Turn Unclear Requests Into Clear Project Briefs.
        </h1>

        <p style={{ fontSize: "18px", lineHeight: 1.7, color: "#64748b", margin: "24px auto" }}>
          BriefReady helps freelancers and teams identify missing requirements,
          clarify client expectations, and prepare actionable project briefs
          before development begins.
        </p>

        <button
          onClick={onLaunch}
          style={{
            display: "inline-flex",
            alignItems: "center",
            gap: "10px",
            padding: "15px 28px",
            border: "none",
            borderRadius: "10px",
            background: "#635bdb",
            color: "#fff",
            fontSize: "16px",
            fontWeight: 600,
            cursor: "pointer"
          }}
        >
          Review a Project <ArrowRight size={18} />
        </button>
      </section>
    </main>
  );
}

