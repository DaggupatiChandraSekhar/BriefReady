
import type { Finding } from "../types/analysis";

export default function EvidenceViewer({
  finding
}: {
  finding: Finding;
}) {
  if (!finding.evidence) {
    return (
      <p className="missing-evidence">
        Not stated
      </p>
    );
  }

  return (
    <blockquote className="evidence-box">
      "{finding.evidence.quote}"
    </blockquote>
  );
}
