
import { useState } from "react";
import { Copy } from "lucide-react";
import type { Question } from "../types/analysis";
import { copyToClipboard } from "../utils/helpers";

export default function Questions({
  questions
}: {
  questions: Question[];
}) {
  const [copied, setCopied] = useState(false);

  const ordered = [...questions].sort((a, b) => {
    const priority = {
      high: 0,
      medium: 1,
      low: 2
    };

    return priority[a.priority] - priority[b.priority];
  });

  async function copyQuestions() {
    const text = ordered
      .map((q, i) => `${i + 1}. ${q.text}`)
      .join("\n");

    const success = await copyToClipboard(text);

    setCopied(success);
    setTimeout(() => setCopied(false), 2000);
  }

  return (
    <div className="editor-content">
      <div className="editor-heading">
        <h3>Questions for your client</h3>

        <button
          className="primary-button"
          onClick={copyQuestions}
          disabled={ordered.length === 0}
        >
          <Copy size={16} />
          {copied ? "Copied!" : "Copy questions"}
        </button>
      </div>

      {ordered.length === 0 ? (
        <p>No outstanding questions were returned.</p>
      ) : (
        ordered.map((question, index) => (
          <article
            className="question-card"
            key={question.id}
          >
            <div className="question-top">
              <strong>Question {index + 1}</strong>

              <span className={`priority ${question.priority}`}>
                {question.priority}
              </span>
            </div>

            <p>{question.text}</p>
          </article>
        ))
      )}
    </div>
  );
}
