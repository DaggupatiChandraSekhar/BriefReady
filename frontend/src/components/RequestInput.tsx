import { useState } from "react";
import { FileText, Sparkles, ArrowRight, ShieldCheck } from "lucide-react";
interface RequestInputProps {
  onAnalyze: (text: string, assisted: boolean) => void;
  loading: boolean;
  initialText: string;
}

export default function RequestInput({
  onAnalyze,
  loading,
  initialText
}: RequestInputProps) {
  const [text, setText] = useState(initialText || "");
  const [assisted, setAssisted] = useState(true);

  function handleSubmit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();

    if (!text.trim() || loading) {
      return;
    }

    onAnalyze(text.trim(), assisted);
  }

  return (
    <form className="redesigned-request-form" onSubmit={handleSubmit}>

      <label
        className="redesigned-input-label"
        htmlFor="project-request"
      >
        Client request
      </label>

      <textarea
        id="project-request"
        className="redesigned-textarea"
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="Describe the project or paste your client's message here..."
        rows={9}
        disabled={loading}
        required
      />

      <div className="redesigned-input-bottom">

        <label className="redesigned-ai-option">
          <input
            type="checkbox"
            checked={assisted}
            onChange={(e) => setAssisted(e.target.checked)}
            disabled={loading}
          />

          <span className="redesigned-checkbox-icon">
            <Sparkles size={16} />
          </span>

          <span>Enable AI-assisted analysis</span>
        </label>

        <span className="redesigned-character-count">
          {text.length} characters
        </span>

      </div>

      <button
        type="submit"
        className="redesigned-analyze-button"
        disabled={loading || !text.trim()}
      >
        {loading ? (
          <>
            Analysing request...
          </>
        ) : (
          <>
            <FileText size={17} />
            Analyse Request
            <ArrowRight size={17} />
          </>
        )}
      </button>

      <p className="redesigned-request-hint">
        <ShieldCheck size={15} />
        Your request will be reviewed for confirmed, unclear and missing details.
      </p>

    </form>
  );
}