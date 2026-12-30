
import type { Finding } from "../types/analysis";

interface Props {
  finding: Finding;
  originalText: string;
}

export default function FindingCard({
  finding,
  originalText
}: Props) {
  const statusClass = finding.status;

  const evidenceValid =
    finding.evidence !== null &&
    originalText.slice(
      finding.evidence.start,
      finding.evidence.end
    ) === finding.evidence.quote;

  return (
    <article className="finding-card">
      <div className="finding-top">
        <span className={`status-badge ${statusClass}`}>
          {finding.status}
        </span>

        <span className="category">
          {finding.category}
        </span>
      </div>

      <h3>{finding.label}</h3>

      <p>{finding.reason}</p>

      {finding.evidence ? (
        <div className="evidence-box">
          <strong>Original evidence</strong>

          <blockquote>
            "{finding.evidence.quote}"
          </blockquote>

          {!evidenceValid && (
            <span className="error-message">
              Evidence does not match the original request.
            </span>
          )}
        </div>
      ) : (
        <div className="missing-evidence">
          Not stated in the original request.
        </div>
      )}
    </article>
  );
}
